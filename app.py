from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection
from datetime import datetime, timedelta
import config
import os
import sqlite3

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'enterprise_secret_key')

# --- DATABASE INITIALIZATION (Auto-bootstrap on startup) ---

def init_db():
    """Ensure all database tables exist. Safe to call multiple times."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create requests table if not exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            sla_deadline TIMESTAMP,
            resolved_at TIMESTAMP,
            escalated INTEGER DEFAULT 0,
            assignee_id INTEGER
        )
    ''')
    
    # Create status_history table if not exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS status_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id INTEGER NOT NULL,
            old_status TEXT,
            new_status TEXT NOT NULL,
            changed_by TEXT NOT NULL,
            changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (request_id) REFERENCES requests(id)
        )
    ''')
    
    # Create users table if not exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL DEFAULT 'Employee'
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on app startup
init_db()

# --- CORE LOGIC FUNCTIONS ---

def calculate_deadline(priority):
    """Calculates the deadline based on priority from config."""
    hours = config.SLA_CONFIG.get(priority, 24)
    return datetime.now() + timedelta(hours=hours)

def get_sla_status(request_row):
    """
    Determines SLA health: WITHIN SLA, APPROACHING, or BREACHED.
    Also handles automated escalation logic.
    """
    if request_row['status'] == 'Closed' or request_row['status'] == 'Resolved':
        return "COMPLETED", False

    # Parse timestamps
    created_at = datetime.strptime(request_row['created_at'], '%Y-%m-%d %H:%M:%S')
    deadline = datetime.strptime(request_row['sla_deadline'], '%Y-%m-%d %H:%M:%S.%f')
    now = datetime.now()

    total_sla_time = (deadline - created_at).total_seconds()
    elapsed_time = (now - created_at).total_seconds()
    
    # Calculate percentage of SLA consumed
    if total_sla_time > 0:
        consumption_ratio = elapsed_time / total_sla_time
    else:
        consumption_ratio = 1.0

    if now > deadline:
        return "BREACHED", True # Should be escalated
    elif consumption_ratio >= config.SLA_WARNING_THRESHOLD:
        return "APPROACHING", False
    else:
        return "WITHIN SLA", False

# --- ROUTES ---

@app.route('/')
def index():
    """Management Dashboard with enterprise metrics."""
    conn = get_db_connection()
    requests_data = conn.execute('SELECT * FROM requests ORDER BY created_at DESC').fetchall()
    
    processed_requests = []
    metrics = {
        'total': 0,
        'breached': 0,
        'escalated': 0,
        'compliance_pct': 100.0,
        'by_status': {},
        'by_priority': {}
    }

    for req in requests_data:
        req_dict = dict(req)
        sla_label, should_escalate = get_sla_status(req_dict)
        
        # Automated Escalation Logic (if enabled in config)
        if should_escalate and config.AUTO_ESCALATE_ON_BREACH and not req_dict['escalated']:
            conn.execute('UPDATE requests SET escalated = 1 WHERE id = ?', (req_dict['id'],))
            conn.commit()
            req_dict['escalated'] = 1

        req_dict['sla_status'] = sla_label
        
        # ===== CALCULATE METRICS =====
        metrics['total'] += 1
        
        # SLA Breaches
        if sla_label == "BREACHED": 
            metrics['breached'] += 1
        
        # Escalations
        if req_dict['escalated']: 
            metrics['escalated'] += 1
        
        # By Status Breakdown
        status = req_dict['status']
        metrics['by_status'][status] = metrics['by_status'].get(status, 0) + 1
        
        # By Priority Breakdown
        priority = req_dict['priority']
        metrics['by_priority'][priority] = metrics['by_priority'].get(priority, 0) + 1
        
        processed_requests.append(req_dict)

    # SLA Compliance Percentage
    if metrics['total'] > 0:
        metrics['compliance_pct'] = round(((metrics['total'] - metrics['breached']) / metrics['total']) * 100, 1)

    conn.close()
    return render_template('index.html', requests=processed_requests, metrics=metrics)

@app.route('/create', methods=('GET', 'POST'))
def create():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        priority = request.form.get('priority', '').strip()

        # ===== INPUT VALIDATION =====
        # Enterprise systems cannot accept invalid data silently.
        # Validation errors must be explicit and actionable.
        errors = []

        if not title or len(title) < 5:
            errors.append('Title must be at least 5 characters.')
        if len(title) > 200:
            errors.append('Title cannot exceed 200 characters.')
        
        if not description or len(description) < 10:
            errors.append('Description must be at least 10 characters.')
        if len(description) > 5000:
            errors.append('Description cannot exceed 5000 characters.')
        
        if priority not in config.SLA_CONFIG:
            errors.append(f'Invalid priority. Must be one of: {", ".join(config.SLA_CONFIG.keys())}')

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('create_request.html', title=title, description=description, priority=priority)

        # ===== REQUEST CREATION =====
        deadline = calculate_deadline(priority)
        
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO requests (title, description, priority, sla_deadline) VALUES (?, ?, ?, ?)',
                         (title, description, priority, deadline))
            
            # Log initial status creation to audit trail
            new_request_id = cursor.lastrowid
            cursor.execute(
                'INSERT INTO status_history (request_id, old_status, new_status, changed_by) VALUES (?, ?, ?, ?)',
                (new_request_id, 'SYSTEM', 'Open', 'System')
            )
            
            conn.commit()
            flash(f'Request #{new_request_id} created successfully. SLA deadline: {deadline.strftime("%Y-%m-%d %H:%M")}', 'success')
        except Exception as e:
            flash(f'Error creating request: {str(e)}', 'danger')
        finally:
            conn.close()
        
        return redirect(url_for('index'))
        
    return render_template('create_request.html')

@app.route('/request/<int:request_id>', methods=('GET', 'POST'))
def manage_request(request_id):
    conn = get_db_connection()
    req = conn.execute('SELECT * FROM requests WHERE id = ?', (request_id,)).fetchone()
    history = conn.execute('SELECT * FROM status_history WHERE request_id = ? ORDER BY changed_at DESC', (request_id,)).fetchall()
    
    if not req:
        conn.close()
        flash('Request not found!', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_status = request.form.get('status', '').strip()
        old_status = req['status']
        
        # ===== WORKFLOW STATE MACHINE VALIDATION =====
        # This is CRITICAL for enterprise integrity.
        # We prevent invalid transitions at the database level.
        allowed_next_statuses = config.WORKFLOW_TRANSITIONS.get(old_status, [])
        
        if new_status == old_status:
            flash('No status change requested.', 'info')
        elif new_status not in allowed_next_statuses:
            # INVALID TRANSITION - Block it
            valid_options = ', '.join(allowed_next_statuses) if allowed_next_statuses else 'None (terminal state)'
            flash(
                f'Invalid workflow transition. Status "{old_status}" cannot transition to "{new_status}". '
                f'Allowed transitions: {valid_options}',
                'danger'
            )
        else:
            # VALID TRANSITION - Execute it
            try:
                conn.execute('UPDATE requests SET status = ? WHERE id = ?', (new_status, request_id))
                
                # Log to Audit Trail (Critical for compliance)
                conn.execute(
                    'INSERT INTO status_history (request_id, old_status, new_status, changed_by) VALUES (?, ?, ?, ?)',
                    (request_id, old_status, new_status, 'Admin')
                )
                
                # Update resolved_at timestamp for terminal states
                if new_status in ['Closed', 'Resolved']:
                    conn.execute('UPDATE requests SET resolved_at = ? WHERE id = ?', (datetime.now(), request_id))
                
                conn.commit()
                flash(f'Status updated: {old_status} → {new_status}', 'success')
            except Exception as e:
                flash(f'Error updating status: {str(e)}', 'danger')

    conn.close()
    
    # Enrich request data with SLA status for display
    req_dict = dict(req) if req else {}
    if req_dict:
        sla_label, should_escalate = get_sla_status(req_dict)
        req_dict['sla_status'] = sla_label
        req_dict['should_escalate'] = should_escalate
    
    return render_template('manage_request.html', request=req_dict, history=history)

if __name__ == '__main__':
    # Production-ready configuration
    # In production (Render), gunicorn will run this instead
    # In development, this allows debug mode locally
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
