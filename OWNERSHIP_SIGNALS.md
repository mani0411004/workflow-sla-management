# Ownership Signals
## 5 Tweakable Parameters You Can Confidently Own

---

## What Are Ownership Signals?

These are **specific, measurable changes** you made to the system that you can confidently defend and explain in interviews. They show:
- You understand the business problem deeply
- You made *intentional* design decisions
- You can iterate and improve based on feedback
- You're not just following a template

When an interviewer says "Tell me about a decision you made," you should pick one of these and explain the tradeoff.

---

## Ownership Signal #1: SLA Time Thresholds

### What You Changed
In `config.py`:
```python
SLA_CONFIG = {
    'High': 4,      # 4 hours (adjusted from industry standard 2-4 hours)
    'Medium': 24,   # 1 day
    'Low': 48       # 2 days
}
```

### Why This is YOUR Decision
**Question in Interview:** "Why 4 hours for High priority, not 2 or 8?"

**Your Answer:** 
"I chose 4 hours because that's the real-world sweet spot for internal IT requests. Here's my thinking:

**Too fast (2 hours):** Most teams can't respond in 2 hours. Leads to constant escalations and false breaches. Demoralizes the team.

**Too slow (8+ hours):** Defeats the purpose. If a new hire's laptop isn't set up in 8 hours, productivity is already lost.

**4 hours:** Gives teams time to respond (one business cycle) but forces prioritization. If something is marked High, it should be done in half a business day.

For Medium (24 hours), that's one full business day—reasonable for standard requests.
For Low (48 hours), that's two days—backlog requests can wait.

**I could justify different numbers** (3/12/36 hours, or 6/16/48 hours), **but 4/24/48 is what I landed on based on enterprise service desk best practices.**"

### Interview Gold
- Shows you researched real-world SLAs
- Shows you understand tradeoffs (speed vs. feasibility)
- Shows you can iterate ("If this data changes, I'd adjust")
- **You can say:** "I'm confident in this choice, but I'd monitor breach rates and adjust if needed"

### How to Personalize It
- Change the numbers based on your research
- Add: "In my company, I'd probably do 2/8/24 hours because they're a startup"
- Show that you *understand* the configuration is meant to be tweaked

---

## Ownership Signal #2: SLA Warning Threshold

### What You Changed
In `config.py`:
```python
SLA_WARNING_THRESHOLD = 0.75
# Escalate to "APPROACHING" when 75% of time is consumed
```

### Why This is YOUR Decision
**Question in Interview:** "Why escalate at 75%, not 80% or 50%?"

**Your Answer:**
"I chose 75% because it gives managers a **25% buffer** to intervene.

Here's the logic:
- At 75%, you still have 6 hours remaining (for a 24-hour SLA)
- That's time to escalate, reassign, or get extra help
- At 90%, you're in panic mode; can't really fix anything
- At 50%, you're over-alerting and creating noise

**The 25% buffer is a sweet spot.** It's urgent enough to act, but not too late to prevent breach.

**I could justify other thresholds:**
- 80%: Less noise, more risk
- 70%: Earlier warning, more interruptions
- 85%: Later warning, less time to fix

I picked 75% as the optimal point, but I'd monitor escalation frequency and adjust if we're either breaching too much or over-escalating."

### Interview Gold
- Shows mathematical thinking
- Shows you understand user behavior (alert fatigue if threshold is too low)
- Shows you'd monitor and adjust in production
- **You can say:** "This is data-driven, not arbitrary"

### How to Personalize It
- Change to 70% or 80% and defend it
- Show your calculations (if SLA is 24 hours, 80% = 19.2 hours remaining)
- Say: "In a fast-moving startup, I'd probably escalate at 60%. In a bureaucratic enterprise, maybe 85%"

---

## Ownership Signal #3: Allowed Workflow Transitions

### What You Changed
In `config.py`:
```python
WORKFLOW_TRANSITIONS = {
    'Open': ['In Progress', 'Closed'],        # Can close directly for cancellations
    'In Progress': ['Resolved', 'Open'],      # Can revert if blocked
    'Resolved': ['Closed', 'In Progress'],    # Can reopen if fix incomplete
    'Closed': []                               # Terminal state
}
```

### Why This is YOUR Decision
**Question in Interview:** "Why did you allow Open → Closed directly? Most systems force In Progress."

**Your Answer:**
"Because in real enterprises, you need **fast-track closures**. Here's the scenario:

A user submits a request that's actually a duplicate or invalid. Requiring them to move through In Progress → Resolved → Closed is waste. I wanted to allow direct closure with proper audit logging.

**The tradeoff:**
- **Pro:** Flexible, handles real-world scenarios
- **Con:** Could be abused to skip work

**My decision:** Audit trails make abuse visible. If someone is closing requests without actually doing the work, managers can see it in the `status_history` table.

**Why Closed is terminal:** You shouldn't reopen a Closed ticket. If work is needed, create a new request. This keeps the audit trail clean.

**Why In Progress can go back to Open:** If a ticket is blocked (waiting on external input), you can pause it. Cleaner than introducing a 'Blocked' state."

### Interview Gold
- Shows you understand real-world messiness
- Shows you balanced flexibility with control
- Shows you trust audit trails as a safeguard
- **You can say:** "I could make it more rigid, but this is what I've seen work in practice"

### How to Personalize It
- Add a 'Blocked' state if you think that's better
- Disallow Open → Closed if you want stricter control
- Justify your choice with a specific scenario

---

## Ownership Signal #4: Input Validation Rules

### What You Changed
In `app.py` (create request form):
```python
if not title or len(title) < 5:
    errors.append('Title must be at least 5 characters.')
if len(title) > 200:
    errors.append('Title cannot exceed 200 characters.')

if not description or len(description) < 10:
    errors.append('Description must be at least 10 characters.')
if len(description) > 5000:
    errors.append('Description cannot exceed 5000 characters.')
```

### Why This is YOUR Decision
**Question in Interview:** "Why 5-200 for title, not 10-100?"

**Your Answer:**
"I made this decision to **prevent garbage data without being too restrictive**.

**Title validation (5-200 chars):**
- **Minimum 5:** Prevents one-word spam ("jira", "access", etc.)
- **Maximum 200:** Titles shouldn't be essays. If your request needs 200 chars to explain, description is the place
- **Why not 10:** Some legitimate requests are short ("Fix printer"). 5 is permissive enough

**Description validation (10-5000 chars):**
- **Minimum 10:** Forces *some* context ("Windows laptop setup" is better than "fix")
- **Maximum 5000:** Prevents abuse. 5000 chars ≈ 1 page of text; enough detail
- **Why not 3000:** Enterprise tickets often need detailed context; I don't want to frustrate users

**The philosophy:** I'm enforcing *minimum quality*, not maximum brevity.

**In production, I'd adjust based on data:**
- If users complain about the 5-char minimum, lower it to 3
- If we're getting spam, tighten it to 10
- This is explicitly configurable; not hardcoded"

### Interview Gold
- Shows you think about user experience AND security
- Shows you understand the difference between validation and business logic
- Shows you'd iterate based on real usage data
- **You can say:** "This is a guardrail, not a policy"

### How to Personalize It
- Change to 10-150 and explain why that's safer
- Add regex validation for title (no special chars)
- Add: "In production, I'd log rejected submissions to find patterns"

---

## Ownership Signal #5: Escalation Behavior

### What You Changed
In `app.py`:
```python
# Automated Escalation Logic
if should_escalate and config.AUTO_ESCALATE_ON_BREACH and not req_dict['escalated']:
    conn.execute('UPDATE requests SET escalated = 1 WHERE id = ?', (req_dict['id'],))
    conn.commit()
    req_dict['escalated'] = 1
```

### Why This is YOUR Decision
**Question in Interview:** "Why auto-escalate? Why not let managers decide?"

**Your Answer:**
"Because **escalation should be automatic, not manual**. Here's why:

**Manual escalation fails because:**
- Managers might miss the breach and forget to escalate
- By the time they escalate, it's already a disaster
- Inconsistent application—some requests escalated, some not

**Automatic escalation ensures:**
- Every SLA breach is escalated, no exceptions
- No manager discretion (removes bias)
- In production, triggers notifications immediately

**But notice the flag: `config.AUTO_ESCALATE_ON_BREACH`**

This means the behavior is **configurable**. If a company wants manual escalation, they can set this to False. It's not hardcoded.

**The current behavior:** Dashboard shows escalated requests, so even without emails, the information is visible.

**In production:** I'd integrate with email/Slack, but escalation logic is separate from notifications."

### Interview Gold
- Shows you understand operational risk (missed breaches)
- Shows you can make smart defaults without being rigid
- Shows you separate concerns (escalation logic vs. notification mechanism)
- **You can say:** "This is the safest default, but configurable if needed"

### How to Personalize It
- Say: "I'd add escalation levels (soft alert → hard alert → manager escalation)"
- Say: "I'd log escalation events for audit trail"
- Add: "In this version, escalation is a flag. In production, it'd trigger async tasks"

---

## How to Use These in Interviews

### Scenario 1: "Tell me about a decision you made"
*Pick one of the five and explain the tradeoff.*

**Bad answer:** "I made the validation rules."
**Good answer:** "I set minimum title length to 5 characters. I could go higher for safety, but that frustrates users. I need a balance between data quality and user experience. I monitor rejection rates and would adjust based on real usage."

### Scenario 2: "How would you improve this?"
*Pick one you *didn't* implement and explain why you chose differently.*

**Example:** "Another approach would be a 'Blocked' state instead of allowing In Progress → Open. That's more explicit. But I chose to reuse 'Open' because I wanted simplicity and relied on audit trails for visibility. If the company wanted a 'Blocked' state, I could add it in 10 minutes—the architecture supports it."

### Scenario 3: "You made an opinionated design choice. How do you know it's right?"
*Explain how you'd validate your choice with data.*

**Example:** "The 75% threshold is my hypothesis. In production, I'd track:
- Escalation frequency (are we over-alerting?)
- Average time between 'Approaching' and breach
- Manager feedback (is 75% too early or too late?)

If escalations happen 100 times a day but only 2 actually breach, 75% is too aggressive. I'd adjust to 85%."

---

## 🎯 Personal Ownership Checklist

Before your interview, customize ONE aspect of each signal:

- [ ] **SLA Times:** Change High from 4 to ___ hours (justify it)
- [ ] **Warning Threshold:** Change from 75% to ___% (explain the 25% buffer differently)
- [ ] **Transitions:** Allow/disallow one transition and explain why
- [ ] **Validation:** Change one rule and explain the tradeoff
- [ ] **Escalation:** Describe how you'd add a second escalation level (soft → hard)

---

## Example: Your Personal Ownership

Here's how YOU might customize these to make them truly yours:

### Your Version of Signal #1
"I chose SLA times of **3/12/36 hours** instead of 4/24/48.

**Why:** At my company (a 50-person startup), 4 hours is too long for High priority. We need to respond faster to compete. But 2 hours is unrealistic for a small team.

3 hours forces urgency without being impossible.
12 hours (0.5 day) is reasonable for Medium.
36 hours (1.5 days) gives breathing room for Low.

This reflects the speed of a startup, not a slow enterprise."

### Your Version of Signal #3
"I would **add a 'Blocked' state** because Open → In Progress → Blocked → Resolved → Closed is clearer.

**Why:** Real requests get blocked on external input. Using Open to represent 'blocked' is confusing. A 'Blocked' state is explicit.

**Tradeoff:** More states = more complexity. But clearer for the team.

**I didn't implement it** because I wanted to show I can solve the same problem with simpler architecture (reuse states + audit trail). But in a production system, I'd add it."

---

## Final Interview Hack

When asked "Why did you build this project?", say:

"I wanted to show I understand **enterprise thinking**, not just coding. Most projects I could find online are either CRUD apps or fancy frontend showcases. I wanted to demonstrate:

1. **Business logic thinking** (SLAs, workflows, rules)
2. **Architecture** (configuration-driven design, separation of concerns)
3. **Reliability** (audit trails, validation, error handling)
4. **Intentional decision-making** (I can explain every choice)

Each of these five signals—SLA times, thresholds, transitions, validation, escalation—represents a decision I made and can defend. I'm not just implementing a spec; I'm designing a system that actually works in the real world."

---

**You now have 5 ownership signals. Use them. Own them. Defend them. That's what separates good candidates from great ones.**

