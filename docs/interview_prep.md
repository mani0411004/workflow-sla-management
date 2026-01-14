# Interview Preparation Guide (Enterprise Edition)

## 1. The "Elevator Pitch"

### 30-Second Pitch (Business Focus)
"I built an **Enterprise Workflow and SLA Management System** that automates the lifecycle of internal business requests. It uses a priority-based engine to assign deadlines and provides real-time visibility into 'SLA Health'. It's designed to prevent operational delays by automatically escalating breached tickets and maintaining a full audit trail for compliance."

### 60-Second Pitch (Technical Focus)
"I developed a backend-focused system using **Python and Flask** that acts as a rules-driven workflow engine. Key features include a **State Machine** that enforces valid status transitions and a **Dynamic SLA Monitor** that classifies tickets as 'Within SLA', 'Approaching', or 'Breached' based on priority-driven thresholds. I used a relational database to maintain an **Audit Trail** of every action, ensuring full accountability. The system is configuration-driven, meaning business rules like SLA hours can be updated in a central config file without changing the core code."

## 2. Safe Interview Answers

### Q: "Why is the UI so simple?"
**Answer**: "In enterprise internal tools, **Logic, Reliability, and Data Integrity** are the priorities. I focused 90% of my effort on the backend state machine, the SLA calculation engine, and the audit trail logic. I wanted to demonstrate that I can build a robust system that handles business rules correctly before worrying about fancy styling."

### Q: "How is this different from a simple CRUD app?"
**Answer**: "A CRUD app just saves and deletes data. This system has **Business Intelligence**:
1. It **calculates** data (deadlines) based on rules.
2. It **monitors** data (SLA health) against the clock.
3. It **enforces** rules (Workflow transitions) to prevent invalid states.
4. It **reacts** to data (Automated Escalation)."

### Q: "How would this scale in a real company?"
**Answer**: "Technically, I would move from SQLite to **PostgreSQL** for better concurrency. Architecturally, I would move the SLA monitoring to a **Background Worker (like Celery)** so the system checks for breaches every minute even if no one is looking at the dashboard."

## 3. Ownership Signals (5 Things You Can Tweak)
*To prove you wrote the code, try changing these in `config.py`:*
1.  **SLA Hours**: Change 'High' from 4 to 2 hours.
2.  **Warning Threshold**: Change `SLA_WARNING_THRESHOLD` from 0.75 to 0.50 (warn earlier).
3.  **Workflow Rules**: Add a new status like 'On Hold' and define its allowed transitions.
4.  **Wording**: Change 'Escalated' to 'Manager Alert' in the templates.
5.  **Priority Levels**: Add a 'Critical' priority with a 1-hour SLA.

## 4. Key Concepts to Remember
1.  **State Machine**: A system that manages transitions between states (Open -> In Progress).
2.  **SLA Consumption**: The percentage of time used vs. time allowed.
3.  **Audit Trail**: A chronological record of "who did what and when".
4.  **Decoupling**: Keeping configuration (`config.py`) separate from logic (`app.py`).
