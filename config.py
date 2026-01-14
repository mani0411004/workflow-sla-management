# ============================================================================
# ENTERPRISE CONFIGURATION FILE
# ============================================================================
# This file centralizes all business rules and SLA policies.
# Changes here are reflected across the system WITHOUT modifying code.
# This is how real enterprise systems remain flexible and maintainable.
# ============================================================================

# SLA TIME LIMITS (in Hours)
# These are calculated from request creation time.
# Business Impact:
#   - High: For critical/blocking issues that harm productivity
#   - Medium: For standard business requests
#   - Low: For enhancements and non-urgent tasks
SLA_CONFIG = {
    'High': 4,      # Critical incidents (e.g., system down, data loss)
    'Medium': 24,   # Standard requests (e.g., new user, password reset)
    'Low': 48       # Low-priority enhancements and minor tasks
}

# SLA WARNING THRESHOLD (Percentage of allocated time consumed)
# When a request crosses this threshold, it moves from "WITHIN SLA" to "APPROACHING".
# Example: 0.75 = Alert managers when 75% of time budget is spent.
# Business Rationale: Provides a 25% buffer to resolve before actual breach.
SLA_WARNING_THRESHOLD = 0.75

# ============================================================================
# WORKFLOW STATE MACHINE (Strict Transitions)
# ============================================================================
# Key: Current Status -> Value: List of Allowed Next Statuses
# Enforced at the application level to prevent invalid state changes.
# This is critical for data integrity and audit trails.
#
# Valid Path Example:
#   Open → In Progress → Resolved → Closed (Normal resolution)
#   Open → Closed (Fast-track for cancellations/duplicates)
# ============================================================================
WORKFLOW_TRANSITIONS = {
    'Open': ['In Progress', 'Closed'],        # Open tickets can move to active work or be rejected
    'In Progress': ['Resolved', 'Open'],      # Can be put on hold if blocked
    'Resolved': ['Closed', 'In Progress'],    # Can reopen if fix incomplete
    'Closed': []                               # Terminal state: No transitions allowed
}

# ============================================================================
# PRIORITY MAPPING TO BUSINESS IMPACT
# ============================================================================
PRIORITY_LEVELS = {
    'High': 'Blocks critical business functions or affects multiple users',
    'Medium': 'Standard business operation, affects normal productivity',
    'Low': 'Enhancements, documentation, or non-blocking issues'
}

# ============================================================================
# ESCALATION RULES
# ============================================================================
# Automatic escalation triggered when SLA is breached.
# In production, this would trigger notifications and manager reviews.
AUTO_ESCALATE_ON_BREACH = True

# ============================================================================
# AUDIT & COMPLIANCE
# ============================================================================
# All status changes are logged automatically for compliance and accountability.
# Managers can review who changed what and when for performance analysis.
ENABLE_AUDIT_TRAIL = True
