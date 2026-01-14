-- schema.sql (Enterprise Version)

DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS requests;
DROP TABLE IF EXISTS status_history;

-- 1. Users Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    role TEXT NOT NULL -- 'Employee', 'Admin', 'Manager'
);

-- 2. Requests Table (Enhanced)
CREATE TABLE requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    priority TEXT NOT NULL, -- 'High', 'Medium', 'Low'
    status TEXT NOT NULL DEFAULT 'Open',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    sla_deadline TIMESTAMP NOT NULL,
    resolved_at TIMESTAMP,
    escalated BOOLEAN DEFAULT 0, -- New: Track escalation status
    assignee_id INTEGER,
    FOREIGN KEY (assignee_id) REFERENCES users (id)
);

-- 3. Status History (Audit Trail)
CREATE TABLE status_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    request_id INTEGER NOT NULL,
    old_status TEXT NOT NULL,
    new_status TEXT NOT NULL,
    changed_by TEXT NOT NULL DEFAULT 'System', -- New: Who made the change
    changed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (request_id) REFERENCES requests (id)
);

-- Seed Data
INSERT INTO users (username, role) VALUES ('Alice', 'Employee');
INSERT INTO users (username, role) VALUES ('Bob', 'Admin');
INSERT INTO users (username, role) VALUES ('Charlie', 'Manager');
