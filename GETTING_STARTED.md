# ⚡ Quick Start (2 Minutes)

## Installation & Run

```bash
# 1. Install Flask (one-time)
pip install flask

# 2. Initialize database (creates workflow.db)
python init_db.py

# 3. Start application
python app.py

# 4. Open browser
# http://127.0.0.1:5000

# 5. Stop (when done)
# Press: Ctrl + C
```

---

## What You'll See

### Dashboard Page
- KPIs (total, compliance %, breached, escalated)
- Request table with all tickets
- Click "Manage" to view/edit

### Create Request
- Click "➕ New Request"
- Fill in: Title, Priority, Description
- Submit

### Manage Request
- View details and SLA status
- Change status (Open → In Progress → Resolved → Closed)
- See audit trail (all changes)

---

## Key Commands

| Task | Command |
|------|---------|
| Install dependencies | `pip install flask` |
| Initialize DB | `python init_db.py` |
| Start app | `python app.py` |
| Stop app | `Ctrl + C` |
| Reset everything | `python init_db.py` + `python app.py` |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Flask not found | `pip install flask` |
| Port 5000 in use | Change port in app.py or kill process |
| Database corrupted | Delete `workflow.db`, run `python init_db.py` |
| Connection refused | Make sure `python app.py` is running |
| Wrong directory | Use `cd` to navigate to project folder |

---

## Demo Flow (5 Minutes)

1. **Create request**: High priority "Setup laptop"
2. **View dashboard**: See it appear with SLA deadline
3. **Manage request**: Update status Open → In Progress → Resolved → Closed
4. **Watch audit trail**: See every change logged
5. **Try invalid transition**: Try Closed → In Progress (will fail)

---

## Configuration

Edit `config.py` to change:
- **SLA_CONFIG**: Priority → Hours (4, 24, 48, etc.)
- **SLA_WARNING_THRESHOLD**: Escalation point (0.75 = 75%)
- **AUTO_ESCALATE_ON_BREACH**: On/Off switch

Then restart: `python app.py`

---

For detailed guide, see **RUN_GUIDE.md**

