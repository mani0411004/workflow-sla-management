# 📌 Interview Cheat Sheet
## Quick Reference for Your SLA Management System

---

## 30-Second Pitch (Copy/Paste Ready)

*"I built a service management system that tracks requests with automatic deadline calculations. The system monitors SLA health (Within SLA, Approaching, Breached) and auto-escalates when deadlines are missed. It enforces a strict workflow state machine so you can't skip steps, and every change is logged for compliance. This solves the real problem of SLA blindness—where teams don't know which requests are about to breach until it's too late."*

---

## 60-Second Technical Pitch

*"It's a Flask-based ITSM system with three core features. First, dynamic SLA calculation—when you create a request with a priority level, the system automatically calculates the deadline. High priority gets 4 hours, Medium gets 24 hours, Low gets 48 hours. This is configuration-driven in config.py.

Second, SLA health monitoring. The system continuously tracks time consumed. At 75% consumption, requests move from 'Within SLA' to 'Approaching', and when breached, they're auto-escalated. Managers get early warnings.

Third, workflow enforcement. It's a state machine—you can't go from Closed to In Progress. Every transition is validated against allowed rules. This prevents process bypass.

Finally, every status change is logged with a timestamp and actor, creating a complete audit trail for compliance."*

---

## Key Talking Points (Memorize These)

### Problem We Solve
"SLA Blindness—teams don't know which requests are about to breach."

### Core Features
1. **Dynamic SLA:** Priority → Deadline (4/24/48 hours)
2. **Health Monitoring:** WITHIN SLA / APPROACHING / BREACHED
3. **Workflow Enforcement:** State machine (Open → In Progress → Resolved → Closed)
4. **Escalation:** Auto-flag when breach detected
5. **Audit Trail:** Every change logged with timestamp & actor

### Why It's Enterprise-Grade
- Configuration-driven (no code changes needed)
- Audit trails (compliance & accountability)
- Workflow enforcement (prevents bypass)
- Input validation (prevents garbage data)
- SLA monitoring (early warnings)

---

## The "Why Simple UI?" Answer

**Question:** "Why is the UI so simple? Can't you use React?"

**Answer:** "By design. In enterprise systems, **correctness > polish**. A broken SLA calculation costs revenue; a missing animation doesn't. I chose to focus on backend reliability. Also, the architecture separates UI from logic completely, so adding React later wouldn't touch the core system. Simplicity is a feature, not a limitation."

---

## The "Why Not CRUD?" Answer

**Question:** "How is this different from a CRUD app?"

**Answer:** "A CRUD app is create/read/update/delete—mostly database operations. This system enforces business rules:
- SLA calculation (derived from priority)
- State machine (validated transitions)
- Escalation logic (automatic flagging)
- Audit trails (immutable history)

The complexity is in business logic, not data storage. If I removed the CRUD but kept the logic, this system would still be valuable."

---

## Architecture Explanation (Whiteboard)

```
User Request
    ↓
Flask Route (/create, /manage, /dashboard)
    ↓
Business Logic (SLA calculation, workflow validation, escalation)
    ↓
SQLite Database (requests, status_history, users)
    ↓
Configuration (config.py - all business rules)
```

**Key Point:** Each layer has a clear responsibility. Business logic is separate from HTTP handling and database queries.

---

## SLA Calculation Flow (Explain This)

1. User creates request with Priority: "High"
2. Look up `config.SLA_CONFIG['High']` → 4 hours
3. Calculate: `deadline = now + 4 hours`
4. Store deadline in database (immutable)
5. On every page load:
   - Calculate: `elapsed = now - created_at`
   - Calculate: `total = deadline - created_at`
   - Calculate: `consumption = elapsed / total`
   - If consumption > 0.75: APPROACHING
   - If elapsed > total: BREACHED
   - Else: WITHIN SLA

**The trick:** Deadline is stored once. Health status is calculated every time (always current).

---

## State Machine (Draw This)

```
┌─────────────────────────────────────────┐
│                                         │
│  [Open] ──────────> [In Progress]       │
│    │                     │              │
│    │                     v              │
│    └──────────> [Resolved] ──> [Closed] │
│                    │  ^                 │
│                    └──┘ (can reopen)    │
│                                         │
│  Closed = Terminal (no further changes) │
└─────────────────────────────────────────┘
```

**Allowed Transitions:**
- Open → In Progress ✓
- Open → Closed ✓ (for cancellations)
- In Progress → Resolved ✓
- In Progress → Open ✓ (if blocked)
- Resolved → Closed ✓
- Resolved → In Progress ✓ (if fix incomplete)
- Closed → Anything ✗ (BLOCKED)

**Why?** Prevents accidental/intentional workflow bypass. Audit trail shows illegal attempts.

---

## Five Ownership Signals (Quick Summary)

### Signal #1: SLA Times (4/24/48 hours)
**Defense:** "Sweet spot for response time. Too fast = impossible, too slow = defeats purpose."

### Signal #2: 75% Threshold
**Defense:** "Gives 25% buffer to intervene before actual breach."

### Signal #3: Allow Open → Closed
**Defense:** "Handles fast-track cancellations. Audit trail prevents abuse."

### Signal #4: Input Validation (5-200 chars)
**Defense:** "Prevents spam without frustrating users. Would adjust based on data."

### Signal #5: Auto-Escalation
**Defense:** "Automatic is safer than manual (managers might forget). Configurable if needed."

---

## Common Questions & Answers

| Q | A |
|---|---|
| Why this project? | "Wanted to show enterprise thinking, not CRUD operations." |
| Why simple UI? | "Backend > Frontend in enterprise. Correctness > polish." |
| How to scale? | "Architecture is DB-agnostic. Move from SQLite to PostgreSQL. Logic unchanged." |
| How different from CRUD? | "Enforces business rules: SLA calculation, workflow validation, escalation." |
| Why no authentication? | "This version simulates 'Admin'. Production would use SSO + RBAC." |
| Why SQLite? | "Simplicity. For production > 100 users, use PostgreSQL." |
| What's most impressive? | "Probably the state machine. Prevents invalid workflows automatically." |
| What would you add? | "Email notifications, RBAC, async workers, caching, search." |
| How'd you test it? | "Unit tests for SLA logic, integration tests for workflows, load tests for scale." |

---

## Live Demo Script (5 Minutes)

### 1. Create Request (1 min)
- Click "New Request"
- Title: "Setup laptop for new hire"
- Priority: High (4-hour SLA)
- Description: "Windows 11, VS Code, Git..."
- Submit → Show success with deadline

### 2. Dashboard (1 min)
- Notice: 1 total, 100% compliance, 0 breached
- Request shows green "Within SLA" badge
- Show metrics at top (compliance %, breached count)

### 3. Manage & Update (2 min)
- Click "Manage"
- Show empty audit trail
- Change: Open → In Progress
- Show audit trail now has entry with timestamp
- Try: Resolved → Closed (works)
- Try: Closed → In Progress (fails with error)

### 4. Config (1 min)
- Show `config.py` in editor
- "Here's where business rules live"
- If you wanted 2-hour SLA for High, just change this line

---

## Red Flags to Avoid

❌ "I added React to make it fancy"
❌ "I put it on AWS"
❌ "I used Docker for deployment"
❌ "It's just a CRUD app"
❌ "The simple UI was all I could do"
❌ "I don't know why I chose 4 hours for SLA"
❌ "I copied this from a tutorial"

✅ "I focused on business logic"
✅ "I kept it simple and focused"
✅ "I chose 4 hours because..."
✅ "The architecture is intentional"
✅ "Every decision has a reason"

---

## Before Every Interview

- [ ] Read this cheat sheet again
- [ ] Practice the 30-second pitch out loud
- [ ] Write out the state machine on paper
- [ ] Be ready to draw the architecture
- [ ] Know your 5 ownership signals
- [ ] Prepare 2-3 demo scenarios
- [ ] Have the README open (if screen sharing)
- [ ] Know your weaknesses (SQLite scale, no RBAC)
- [ ] Know how you'd fix them (PostgreSQL, SSO)

---

## Closing Statement (Use This)

*"What I learned from building this is that enterprise systems are about business logic, not just features. SLA management, workflow enforcement, audit trails—these are what make systems reliable and compliant. I'd rather build something boring that works than something fancy that breaks."*

---

**You've got this. Confidence + Preparation = Success. 🚀**

