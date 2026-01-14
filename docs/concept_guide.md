# Concept Guide: Workflow, Approval & SLA Management System

## 1. Big Picture: What is this and why do we need it?

### The Problem
Imagine a company where employees need things: a new laptop, travel reimbursement, or software access.
*   **Without a system**: They send an email to IT or HR.
    *   "Hey, I need a laptop."
    *   HR Manager is on leave. Email gets lost.
    *   Employee waits 2 weeks. Work stops.
    *   Manager asks: "Why didn't you approve this?"
    *   HR says: "I didn't see the email."
*   **The Result**: Chaos, blame games, and lost money.

### The Solution
A **Workflow & SLA Management System** replaces emails with a structured process.
1.  **Centralized**: All requests go into one database. No lost emails.
2.  **Trackable**: Everyone knows who has the ball. "It's pending with John."
3.  **Time-Bound (SLA)**: The system knows *when* it should be done. If it's late, it screams (alerts).

### Who uses it?
*   **Requester (Employee)**: "I need X." (Raises request)
*   **Actioner (Admin/IT/HR)**: "I approve/reject X." (Processes request)
*   **Manager**: "How many requests are late?" (Views reports)

---

## 2. Real-Life Scenario (Story Mode)

**Meet Rahul, a Software Engineer.**
Rahul joins a new project and needs access to the production server *urgently* to fix a bug.

**Scenario A: The Old Way (Email/Phone)**
1.  Rahul emails his manager: "Need access."
2.  Manager is in meetings and forgets.
3.  4 hours pass. The bug is still there. Customers are angry.
4.  Rahul calls Manager. Manager says, "Oh, send a mail to IT."
5.  IT says, "We need a ticket number."
6.  **Result**: 2 days delay.

**Scenario B: With Our System**
1.  Rahul logs in, clicks **"New Request"**.
2.  Selects **"Server Access"** and Priority **"High"**.
3.  The System immediately calculates the deadline: **4 Hours**.
4.  The System puts the request in the **"Open"** queue for the IT Admin.
5.  **2 Hours Later**: The IT Admin hasn't opened it. The system highlights it in **YELLOW** (Warning).
6.  **3.5 Hours Later**: Still not done. The system marks it **RED** (Breach Imminent).
7.  IT Admin sees the red flag, prioritizes it, and grants access.
8.  **Result**: Access granted in 3.5 hours. SLA met.

---

## 3. Core Concepts (The "Interview Definitions")

### What is a Workflow?
A workflow is a series of **States** a request moves through. It's the "lifecycle" of a task.
*   **Example**: `Open` (New) -> `In Progress` (Working on it) -> `Resolved` (Done) -> `Closed` (Confirmed).
*   **Rule**: You can't go from `Open` to `Closed` without doing the work. The system enforces this.

### What is an SLA (Service Level Agreement)?
It is a **promise** of time.
*   "We promise to fix High Priority issues in 4 hours."
*   "We promise to fix Low Priority issues in 2 days."
*   **SLA Tracking**: The timer starts the moment the request is created.

### What is Escalation?
When the SLA is broken (Breached), the issue must be "escalated" (raised to a higher level).
*   **Level 1**: IT Admin handles it.
*   **Breach**: System emails the IT Manager.
*   **Why?** To ensure accountability.

---

## 4. Complete System Flow (Step-by-Step)

1.  **User Raises Request**: Inputs details and selects Priority (High/Medium/Low).
2.  **System Calculation**:
    *   Saves request to DB.
    *   Looks up SLA Rule (e.g., High = 4 hours).
    *   Calculates `Deadline = Current Time + 4 hours`.
    *   Sets Status = `Open`.
3.  **Admin Dashboard**: Admin sees a list of requests sorted by *Deadline* (Urgent first).
4.  **Processing**:
    *   Admin clicks "Start". Status -> `In Progress`.
    *   Admin fixes issue. Status -> `Resolved`.
5.  **Time Tracking**: Every time the dashboard loads, the system checks: `Is Current Time > Deadline?`
    *   If YES and Status is not Closed -> **SLA BREACH**.
6.  **Completion**: User or Admin marks it `Closed`. The "Stopwatch" stops.
