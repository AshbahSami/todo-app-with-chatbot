---
name: secure-tool-ownership
description: Enforce strict user ownership rules in MCP tools, API endpoints and DB queries for the todo app. Use whenever working on tools, routes or queries that touch Tasks, Conversations or Messages. Load automatically on keywords: ownership, user_id check, isolation, "only own tasks", 403 forbidden.
---

# Secure Ownership Enforcement Skill

## Golden Rule (non-negotiable)

Every operation that reads or writes Tasks / Messages / Conversations MUST filter or validate by authenticated user_id.

## Checklist (apply to every tool / endpoint)

- [ ] Path param user_id must == JWT.sub / current_user.id
- [ ] DB query always includes WHERE user_id = :current_user_id
- [ ] On create → automatically set .user_id = current_user.id
- [ ] On update/delete/complete → verify task.user_id == current_user.id else 403
- [ ] Return {status: "error", message: "You do not have permission to access this task"} on violation

## Example Query Patterns (SQLModel)

```python
# List
select(Task).where(Task.user_id == current_user.id)

# Get one
select(Task).where(Task.id == task_id, Task.user_id == current_user.id)

# Create
Task(user_id=current_user.id, ...)