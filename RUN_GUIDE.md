# 🚀 Run Guide
## How to Run the Workflow, Approval & SLA Management System

---

## 📋 Prerequisites

Before running this project, ensure you have:

- **Python 3.7 or higher** (tested on 3.10)
- **pip** (Python package manager, usually comes with Python)
- **Git** (optional, for cloning the repository)
- **A terminal/command prompt**
- **A web browser** (Chrome, Firefox, Safari, etc.)

### Check Your Python Installation

```bash
python --version
```

Should show something like: `Python 3.10.0` or higher

---

## 📥 Installation

### Option 1: Fresh Installation (Recommended)

#### Step 1: Navigate to Project Directory
```bash
cd "path/to/Workflow, Approval & SLA Management System"
```

#### Step 2: Create Virtual Environment (Optional but Recommended)
This isolates project dependencies from your system Python.

**On Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

You should see `(.venv)` appear in your terminal, indicating the virtual environment is active.

#### Step 3: Install Dependencies
```bash
pip install flask
```

That's it! Flask is the only external dependency. SQLite3 comes with Python.

#### Step 4: Initialize Database
```bash
python init_db.py
```

You should see:
```
Database initialized successfully.
```

This creates a fresh `workflow.db` file with the schema and seed data (3 demo users).

#### Step 5: Run the Application
```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

#### Step 6: Access in Browser
Open your browser and go to:
```
http://127.0.0.1:5000
```

You should see the **Management Dashboard** with the welcome message.

---

## 🎮 Using the Application

### Dashboard Page (`/`)
The main page showing:
- **KPIs**: Total requests, SLA compliance %, breached count, escalated count
- **Breakdown**: Requests by status and priority
- **Request Queue**: Table of all requests sorted by newest first
- **Manage Button**: Click to view/edit individual requests

### Create Request Page (`/create`)
1. Click **"➕ New Request"** in the header
2. Fill in the form:
   - **Title**: Brief request summary (5-200 chars)
   - **Priority**: Select High/Medium/Low
   - **Description**: Detailed explanation (10-5000 chars)
3. Click **"✓ Submit Request"**
4. You'll see a success message with the request ID and SLA deadline
5. Redirected to dashboard showing your new request

### Manage Request Page (`/request/<id>`)
1. Click **"Manage"** button on any request
2. You'll see:
   - **Request Details**: Title, description, priority, status, SLA deadline
   - **SLA Status**: Visual indicator (Within SLA/Approaching/Breached)
   - **Audit Trail**: Complete history of all status changes (right panel)
3. **Change Status**:
   - Select new status from dropdown
   - Click **"Update Workflow State"**
   - See validation messages if transition is invalid
   - Audit trail updates automatically
4. Click **"← Back to Dashboard"** to return

---

## 🔄 Workflow Example (Step-by-Step)

### Scenario: Create and Close a High-Priority Request

#### Step 1: Create Request
```
Navigate to /create
Title: "Setup Windows laptop for new hire"
Priority: High (4-hour SLA)
Description: "Install VS Code, Git, Node.js, and setup GitHub access"
Submit
```
**Result**: Request created with 4-hour deadline

#### Step 2: View Dashboard
```
Dashboard shows:
- Total: 1
- Compliance: 100%
- Breached: 0
- Status badge: "Within SLA" (green)
- Priority badge: "High"
```

#### Step 3: Open Request Details
```
Click "Manage" button
See audit trail: "SYSTEM → Open (timestamp)"
Current status: Open
SLA Health: Within SLA
```

#### Step 4: Move to In Progress
```
Select "In Progress" from dropdown
Click "Update Workflow State"
Success message: "Status updated: Open → In Progress"
Audit trail updated with new entry
```

#### Step 5: Resolve Request
```
Select "Resolved" from dropdown
Click "Update Workflow State"
Success message: "Status updated: In Progress → Resolved"
resolved_at timestamp recorded
```

#### Step 6: Close Request
```
Select "Closed" from dropdown
Click "Update Workflow State"
Success message: "Status updated: Resolved → Closed"
SLA Health shows: "COMPLETED"
```

#### Step 7: View Audit Trail
Complete history should show:
```
Resolved → Closed (by Admin, T=final)
In Progress → Resolved (by Admin, T=earlier)
Open → In Progress (by Admin, T=earlier)
SYSTEM → Open (T=creation)
```

---

## ⚠️ Testing Invalid Transitions

Try these to see the validation work:

### Invalid: Closed → In Progress
1. Create a request and close it
2. On closed request, try to select "In Progress"
3. Click "Update Workflow State"
4. **Error message**: "Invalid workflow transition. Status 'Closed' cannot transition to 'In Progress'. Allowed transitions: None (terminal state)"

### Invalid: Closed → Resolved
1. Same as above, try "Resolved"
2. **Error message**: Same as above

### Valid: Closed → (nothing, terminal state)
- Closed requests cannot transition anywhere
- This is by design to prevent reopening completed tickets

---

## 🧪 Testing Scenarios

### Scenario 1: Test SLA Health Changes (Advanced)

To simulate time passing and watch SLA health change:

```bash
python simulate_breach.py
```

This tool advances the system time to test SLA monitoring. Follow the prompts to:
- Create a request
- View initial SLA status
- Simulate time passing
- Watch status change from WITHIN SLA → APPROACHING → BREACHED

### Scenario 2: Test Priority-Based SLAs

1. Create 3 requests with different priorities:
   - High: "Server is down" (4-hour SLA)
   - Medium: "New user account" (24-hour SLA)
   - Low: "Update documentation" (48-hour SLA)

2. Check dashboard - all three appear with different priorities

3. View each request - notice different deadlines

### Scenario 3: Test Escalation (Future Timestamps)

1. Create a High-priority request
2. Update database directly (advanced):
   ```sql
   UPDATE requests SET sla_deadline = datetime('now', '-1 hour') 
   WHERE id = 1;
   ```
3. Refresh dashboard
4. Request now shows as BREACHED with ESCALATED flag

---

## 🛑 Stopping the Application

While the application is running, you'll see the terminal blocked. To stop:

**Press:** `Ctrl + C` (hold Control and press C)

You should see:
```
Keyboard interrupt received, exiting.
```

The application stops and your terminal returns to normal.

---

## 🔄 Restarting the Application

### To Restart (Keep Same Data)
```bash
python app.py
```

Database remains intact with all previous requests and history.

### To Reset (Wipe Everything)
```bash
python init_db.py
python app.py
```

This:
1. Drops all tables
2. Recreates schema fresh
3. Inserts 3 demo users
4. Deletes all request data
5. Starts fresh application

---

## 📁 File Locations

After running, you'll see:

```
Workflow, Approval & SLA Management System/
├── workflow.db          # ← Database file (created by init_db.py)
├── app.py               # ← Main application
├── config.py            # ← Business rules
├── init_db.py           # ← Database initialization
└── templates/           # ← HTML files
    └── *.html
```

**Important**: Don't delete `workflow.db` unless you want to reset all data.

---

## 🐛 Troubleshooting

### Issue: "Flask not found" Error

**Error Message:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install flask
```

Then retry:
```bash
python app.py
```

---

### Issue: Port Already in Use

**Error Message:**
```
OSError: [Errno 48] Address already in use
```

This means something else is using port 5000.

**Solutions:**
1. Stop other applications using port 5000
2. Or, modify `app.py` to use different port:
   ```python
   if __name__ == '__main__':
       app.run(debug=True, port=5001)  # Changed from 5000
   ```

---

### Issue: "Address already in use" (WSL/Linux)

**Solution:**
Kill the process using the port:

```bash
# Find process using port 5000
lsof -i :5000

# Kill it (replace PID with the process ID)
kill -9 <PID>
```

---

### Issue: Database File Corrupted

**Error Message:**
```
sqlite3.DatabaseError: database disk image is malformed
```

**Solution:**
```bash
# Delete corrupted database
rm workflow.db  # On Windows: del workflow.db

# Recreate it
python init_db.py

# Run application
python app.py
```

---

### Issue: Templates Not Found

**Error Message:**
```
jinja2.exceptions.TemplateNotFound: index.html
```

**Cause**: Running from wrong directory

**Solution:**
```bash
# Make sure you're in the project root directory
cd "path/to/Workflow, Approval & SLA Management System"

# Then run
python app.py
```

---

### Issue: Browser Shows "Connection Refused"

**Error Message:**
```
This site can't be reached
127.0.0.1 refused to connect
```

**Cause**: Application isn't running

**Solution:**
1. Check terminal - did Flask start successfully?
2. Run again: `python app.py`
3. Wait for Flask to print "Running on http://127.0.0.1:5000"
4. Then access in browser

---

## 🌐 Accessing from Other Devices

### On the Same Network (Local Network)

1. Find your machine's IP address:

   **Windows:**
   ```bash
   ipconfig
   ```
   Look for "IPv4 Address" (usually 192.168.x.x or 10.x.x.x)

   **macOS/Linux:**
   ```bash
   ifconfig
   ```
   Look for "inet" address

2. Modify `app.py`:
   ```python
   if __name__ == '__main__':
       app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. Access from another device:
   ```
   http://<YOUR_IP>:5000
   ```

   Example: `http://192.168.1.100:5000`

---

## 📊 Database Management

### View Database Tables (Command Line)

If you have SQLite3 installed:

```bash
sqlite3 workflow.db
```

Then in the SQLite prompt:

```sql
-- View all tables
.tables

-- View requests
SELECT id, title, priority, status, sla_deadline FROM requests;

-- View audit trail
SELECT * FROM status_history;

-- Exit
.quit
```

### Backup Database

```bash
# Create a backup copy
cp workflow.db workflow.db.backup  # macOS/Linux
copy workflow.db workflow.db.backup # Windows
```

### Restore from Backup

```bash
cp workflow.db.backup workflow.db  # macOS/Linux
copy workflow.db.backup workflow.db # Windows
```

---

## ⚙️ Configuration Changes

### Adjust SLA Times

Edit `config.py`:

```python
SLA_CONFIG = {
    'High': 4,      # Change to 2, 6, 8, etc.
    'Medium': 24,   # Change to 12, 48, etc.
    'Low': 48       # Change to 72, etc.
}
```

Then restart:
```bash
python app.py
```

**New requests will use updated SLA times.**
**Existing requests keep their original deadlines.**

### Adjust Escalation Threshold

Edit `config.py`:

```python
SLA_WARNING_THRESHOLD = 0.75  # Change to 0.80, 0.70, etc.
```

0.75 = Show "Approaching" at 75% of time consumed

Then restart application.

### Disable Auto-Escalation

Edit `config.py`:

```python
AUTO_ESCALATE_ON_BREACH = False  # Change from True
```

Breached requests won't be auto-flagged.

### Add New Workflow State

**This is more complex - requires database schema change**

1. Edit `schema.sql` - add new state to status check
2. Run `python init_db.py` to recreate (loses all data)
3. Edit `config.py` - update WORKFLOW_TRANSITIONS
4. Restart application

---

## 🎓 Quick Start Cheat Sheet

```bash
# 1. Install dependencies
pip install flask

# 2. Initialize database
python init_db.py

# 3. Start application
python app.py

# 4. Open browser
# Go to: http://127.0.0.1:5000

# 5. Stop application
# Press: Ctrl + C

# 6. Reset everything
python init_db.py
python app.py
```

---

## 📝 Typical Workflow

### Daily Use
```
1. Open terminal
2. cd to project directory
3. python app.py
4. Open browser: http://127.0.0.1:5000
5. Create/manage requests
6. Press Ctrl+C to stop when done
```

### For Interviews/Demos
```
1. python init_db.py  (fresh database)
2. python app.py
3. Browser: http://127.0.0.1:5000
4. Follow demo script in QUICK_REFERENCE.md
5. Ctrl+C to stop
```

### Testing
```
1. python init_db.py
2. python app.py
3. Follow testing scenarios above
4. Ctrl+C to stop
```

---

## 🆘 Getting Help

### If Something Breaks

1. **Read error message carefully** - it often tells you the problem
2. **Check this guide** - most issues listed above
3. **Reset database**: `python init_db.py`
4. **Restart application**: `python app.py`
5. **Check file permissions** - can Python write to the directory?

### Common Fix Sequence

```bash
# Stop current application (Ctrl+C in terminal)

# Verify Python works
python --version

# Verify Flask is installed
pip install flask

# Reset database
python init_db.py

# Start fresh
python app.py
```

---

## 🎉 Success!

If you see this in your browser:

```
🎯 Management Dashboard
Real-time operational metrics and SLA health overview

[Metrics displayed]
[Request table displayed]
```

**Congratulations! The system is running successfully.** 🚀

---

## 📚 Next Steps

1. **Create a request** - Try all three priorities
2. **Manage requests** - Update statuses and watch audit trail
3. **Explore invalid transitions** - Try to break the state machine
4. **Check dashboard metrics** - See how they update
5. **Review config.py** - Understand the business rules
6. **Prepare for interviews** - Use QUICK_REFERENCE.md

---

**Need more details? Check:**
- **README.md** - System documentation
- **INTERVIEW_GUIDE.md** - Q&A preparation
- **config.py** - Configuration options
- **app.py** - Application code

**You're all set! Enjoy running the system. 🎉**

