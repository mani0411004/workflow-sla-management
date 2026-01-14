# 📖 Complete Run & Setup Guide

## Overview

Your **Workflow, Approval & SLA Management System** is ready to run! This guide covers everything from installation to troubleshooting.

---

## ⚡ **Super Quick Start (30 seconds)**

```bash
# Terminal - Run these 3 commands:

pip install flask
python init_db.py
python app.py

# Then open browser to: http://127.0.0.1:5000
```

That's it! Your system is running.

---

## 📋 **Step-by-Step Setup**

### **Step 1: Install Flask**

Flask is the only dependency (SQLite comes with Python).

```bash
pip install flask
```

**Windows users:** If `pip` not found, try:
```bash
python -m pip install flask
```

**Verification:**
```bash
python -c "import flask; print(flask.__version__)"
```

Should print a version number (e.g., `2.0.1`).

---

### **Step 2: Navigate to Project Directory**

```bash
# Example path - adjust to your location
cd "C:\Users\YourName\OneDrive\Desktop\Workflow, Approval & SLA Management System"
```

**Verify you're in the right place:**
```bash
# List files - you should see:
# app.py, config.py, database.py, init_db.py, schema.sql, templates/, static/

dir          # Windows
ls           # macOS/Linux
```

---

### **Step 3: Initialize Database**

Creates the `workflow.db` file with fresh schema.

```bash
python init_db.py
```

**Expected output:**
```
Database initialized successfully.
```

**What it does:**
- Creates SQLite database file
- Creates 3 tables: `requests`, `status_history`, `users`
- Inserts 3 demo users (Alice, Bob, Charlie)
- Ready for first request

---

### **Step 4: Start Flask Application**

```bash
python app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

**This means:**
- ✅ Server is running on `localhost:5000`
- ✅ Ready to accept browser requests
- ✅ Changes auto-reload (debug mode)

---

### **Step 5: Open Browser**

Go to: **`http://127.0.0.1:5000`**

**You should see:**
- Professional header: "📊 Workflow & SLA Management"
- Management Dashboard with KPIs
- Active Request Queue (empty initially)
- "➕ New Request" button

---

### **Step 6: Test the System**

#### Create Your First Request:
1. Click **"➕ New Request"**
2. Fill in:
   - **Title**: "Setup new laptop"
   - **Priority**: High
   - **Description**: "Install Windows updates, VS Code, Git configuration"
3. Click **"✓ Submit Request"**
4. See success: "Request #1 created successfully. SLA deadline: ..."

#### View on Dashboard:
1. Redirected to Dashboard automatically
2. See **1 total request**
3. **100% compliance** (not breached)
4. Request shows with:
   - Green **"Within SLA"** badge
   - **High** priority
   - **Open** status
   - **ESCALATED** flag if applicable

#### Manage Request:
1. Click **"Manage"** button
2. See full details including:
   - SLA deadline (4 hours from creation for High)
   - Empty audit trail initially
3. Change status:
   - Dropdown: Select **"In Progress"**
   - Click **"Update Workflow State"**
4. Audit trail updates with entry:
   - `Open → In Progress (by Admin, timestamp)`
5. Continue: In Progress → Resolved → Closed
6. See complete audit trail showing all 4 changes

---

## 🛑 **Stopping the Application**

In your terminal where Flask is running:

```
Press: Ctrl + C
```

(Hold Control key, press C)

**You'll see:**
```
Keyboard interrupt received, exiting.
```

Terminal returns to normal. The server is stopped.

---

## 🔄 **Restarting the Application**

### **To Continue with Same Data:**
```bash
python app.py
```

All your requests and history are preserved (saved in `workflow.db`).

### **To Start Fresh (Reset Everything):**
```bash
python init_db.py
python app.py
```

This:
1. Drops all tables and recreates them
2. Deletes all requests and history
3. Resets users to default (Alice, Bob, Charlie)
4. Starts with empty database

---

## 📊 **Testing & Demo Flow (5 Minutes)**

Perfect for showing others or practicing for interviews:

### **Setup (1 min):**
```bash
python init_db.py    # Fresh database
python app.py        # Start server
# Open: http://127.0.0.1:5000
```

### **Demo (4 min):**

**Minute 1 - Create Request:**
- Click "New Request"
- Create: "Urgent: Fix production bug" (High priority)
- Submit → See deadline calculated

**Minute 2 - Dashboard:**
- Show KPIs
- "1 total, 100% compliance"
- Request with "Within SLA" badge

**Minute 3 - Manage Request:**
- Click "Manage"
- Show request details
- Show empty audit trail

**Minute 4 - Update Status & Show Workflow:**
- Change: Open → In Progress
  - Success message appears
  - Audit trail updated
- Change: In Progress → Resolved
  - Another audit trail entry
- Try: Resolved → Open (works, allowed)
- Change back: Open → In Progress → Resolved
- Change: Resolved → Closed
  - Now in terminal state
- Show complete audit trail (4-5 entries)

---

## 🎯 **Key System Features to Show**

### **1. SLA Calculation**
- High priority: 4 hours deadline
- Medium priority: 24 hours deadline
- Low priority: 48 hours deadline
- Visible in request detail page

### **2. SLA Health Badges**
- 🟢 **Within SLA**: Good (green)
- 🟡 **APPROACHING**: Warning (yellow)
- 🔴 **BREACHED**: Critical (red)
- ⚪ **COMPLETED**: Done (gray)

### **3. Workflow State Machine**
- Valid transitions enforced
- Invalid transitions blocked
- Example: Try Closed → In Progress (blocked with error)

### **4. Audit Trail**
- Every status change logged
- Timestamps recorded
- Actor tracked (by Admin)
- Right-side panel on request detail page

### **5. Dashboard Metrics**
- Total requests
- SLA compliance percentage
- Breached count
- Escalated count
- Breakdown by status
- Breakdown by priority

---

## ⚙️ **Configuration Changes**

Want to adjust business rules? Edit `config.py`:

### **Change SLA Times:**
```python
SLA_CONFIG = {
    'High': 4,      # Change to 2, 6, 8, etc.
    'Medium': 24,   # Change to 12, 18, 48, etc.
    'Low': 48       # Change to 72, 96, etc.
}
```

### **Change Escalation Threshold:**
```python
SLA_WARNING_THRESHOLD = 0.75  # Change to 0.70, 0.80, etc.
```
(0.75 means: warn when 75% of time is consumed)

### **Disable Auto-Escalation:**
```python
AUTO_ESCALATE_ON_BREACH = False  # Was True
```

**After changing config.py:**
1. Save file
2. Restart Flask: `Ctrl+C` then `python app.py`
3. **New requests** use new rules
4. **Existing requests** keep original deadlines

---

## 🐛 **Common Issues & Fixes**

### **Issue #1: "ModuleNotFoundError: No module named 'flask'"**

**Cause:** Flask not installed

**Fix:**
```bash
pip install flask
```

**Verification:**
```bash
pip show flask
```

Should show Flask details.

---

### **Issue #2: "Address already in use" (port 5000)**

**Cause:** Another app using port 5000

**Quick Fix:** Wait a minute and try again

**Better Fix:** Use different port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Changed from 5000
```

Then access: `http://127.0.0.1:5001`

---

### **Issue #3: "jinja2.exceptions.TemplateNotFound: index.html"**

**Cause:** Running from wrong directory

**Fix:**
```bash
cd "C:\path\to\Workflow, Approval & SLA Management System"
python app.py
```

---

### **Issue #4: "sqlite3.DatabaseError: database disk image is malformed"**

**Cause:** Database file corrupted

**Fix:**
```bash
# Delete corrupted database
del workflow.db    # Windows
rm workflow.db     # macOS/Linux

# Recreate it
python init_db.py

# Run again
python app.py
```

---

### **Issue #5: Browser shows "Connection refused"**

**Cause:** Flask not running

**Fix:**
1. Check terminal - Flask should say "Running on http://127.0.0.1:5000"
2. If not, restart: `python app.py`
3. Wait for Flask startup message
4. Refresh browser

---

### **Issue #6: Port 5000 won't release even after Ctrl+C**

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -i :5000
kill -9 <PID>
```

---

## 📁 **File Structure**

After running, your directory contains:

```
Workflow, Approval & SLA Management System/
│
├── app.py                    ← Main Flask application
├── config.py                 ← Business rules & config
├── database.py               ← Database helper
├── init_db.py                ← Database initialization
├── schema.sql                ← Database schema
│
├── workflow.db               ← Database file (created by init_db.py)
│
├── templates/                ← HTML templates
│   ├── layout.html           ← Header/footer
│   ├── index.html            ← Dashboard
│   ├── create_request.html   ← Form
│   └── manage_request.html   ← Detail page
│
├── static/
│   └── style.css             ← Styling
│
└── [documentation files]
    ├── README.md
    ├── RUN_GUIDE.md
    ├── GETTING_STARTED.md
    └── ...
```

---

## 💾 **Database Operations**

### **Backup Your Data**
```bash
copy workflow.db workflow.db.backup    # Windows
cp workflow.db workflow.db.backup      # macOS/Linux
```

### **Restore from Backup**
```bash
copy workflow.db.backup workflow.db    # Windows
cp workflow.db.backup workflow.db      # macOS/Linux
```

### **View Database (Advanced)**

If you have SQLite3 CLI:
```bash
sqlite3 workflow.db

# In SQLite prompt:
SELECT * FROM requests;
SELECT * FROM status_history;
.quit
```

---

## 🌐 **Access from Other Devices**

To access from another computer on your network:

### **1. Find Your IP Address**

**Windows:**
```bash
ipconfig
```
Look for "IPv4 Address" (e.g., `192.168.1.100`)

**macOS/Linux:**
```bash
ifconfig
```
Look for "inet" address

### **2. Edit `app.py`**

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### **3. From Another Device**

```
http://<YOUR_IP>:5000
```

Example: `http://192.168.1.100:5000`

---

## 📚 **Documentation Files**

| File | Purpose |
|------|---------|
| **GETTING_STARTED.md** | Ultra-quick start (this file's summary) |
| **RUN_GUIDE.md** | Detailed run guide with troubleshooting |
| **README.md** | System documentation & features |
| **INTERVIEW_GUIDE.md** | Q&A for interviews |
| **QUICK_REFERENCE.md** | Interview cheat sheet |
| **OWNERSHIP_SIGNALS.md** | Design decisions explained |

---

## ✅ **Checklist: Ready to Run?**

Before starting, verify:

- [ ] Python 3.7+ installed (`python --version`)
- [ ] Flask installed (`pip install flask`)
- [ ] In correct directory (has `app.py`, `config.py`, etc.)
- [ ] Can open terminal/command prompt
- [ ] Have a web browser (Chrome, Firefox, etc.)

---

## 🚀 **Final Summary**

```bash
# Copy-paste these 3 commands:

pip install flask
python init_db.py
python app.py

# Then:
# 1. Open browser to http://127.0.0.1:5000
# 2. Create a request
# 3. Update its status
# 4. Watch the audit trail
# 5. Press Ctrl+C to stop
```

**That's it! You're running an enterprise SLA management system.** 🎉

---

## 📞 **Still Need Help?**

### If Something Goes Wrong:
1. **Read the error message** - it tells you the problem
2. **Check this guide** - most issues are covered above
3. **Reset**: `python init_db.py` then `python app.py`
4. **Check logs**: Error messages in terminal are your clue

### For Detailed Help:
- **RUN_GUIDE.md** - Comprehensive guide with all scenarios
- **README.md** - System documentation
- **config.py** - Understand business rules
- **app.py** - Review application code

---

**You're all set! Enjoy running the system. 🚀**

