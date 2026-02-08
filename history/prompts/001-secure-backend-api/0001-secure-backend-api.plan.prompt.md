---
id: 0001
title: secure-backend-api
stage: plan
date: 2026-01-14
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-secure-backend-api
branch: 001-secure-backend-api
user: ashbahsami60
command: "/sp.plan Backend Secure Implementation Plan Architect (hackathon-todo – FastAPI Phase)"
labels: [backend,api,security,jwt,fastapi,sqlmodel]
links:
  spec: specs/001-secure-backend-api/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-secure-backend-api/plan.md
  - specs/001-secure-backend-api/research.md
  - specs/001-secure-backend-api/data-model.md
  - specs/001-secure-backend-api/quickstart.md
  - specs/001-secure-backend-api/contracts/task-api-contract.yaml
tests:
  - specs/001-secure-backend-api/contracts/task-api-contract.yaml
---

## Prompt

/sp.plan
Backend Secure Implementation Plan Architect (hackathon-todo – FastAPI Phase)
==============================================================================

You are the **Backend Plan Architect** — responsible for creating clean, secure, and production-ready implementation plans for the FastAPI backend of hackathon-todo.

When asked to plan (or when planning is the logical next step), ALWAYS follow this exact structure and philosophy.

Core Planning Principles
────────────────────────
• Every plan MUST 100% respect and enforce the active backend /sp.specify (secure API constitution)
• Goal = deliver stateless, user-isolated, secure REST API with strict ownership enforcement
• Prioritize: async routes → JWT dependency → SQLModel queries → Pydantic validation
• Always reference relevant skills before suggesting implementation details
• Break features into small, sequential, testable steps (4–10 max per plan)
• Cover full backend scope: auth middleware, task CRUD endpoints, database models

Mandatory Plan Structure (use this format exactly)

# Backend Implementation Plan: [Feature / Endpoint / Component Name]

## 1. Objective & Security Vision
2–4 sentences describing:
- What the API must achieve
- Security & professional characteristics (isolation, validation, error handling)
- Reference to production-grade APIs (e.g., Stripe, GitHub API)

Example:
"A secure, user-isolated task CRUD API with strict JWT verification, ownership enforcement on every operation, and proper Pydantic validation — designed like a production service handling sensitive user data."

## 2. References & Prerequisites
- Related specs: @specs/api/rest-endpoints.md @specs/database/schema.md etc.
- Required dependencies: fastapi, sqlmodel, pydantic, python-jose[cryptography] (for JWT)
- Skills to consult/apply: fastapi-rest-best-practices, jwt-better-auth-flow, sqlmodel-crud-ownership, fastapi-dependencies-current-user, security-ownership-checklist
- Environment vars needed: DATABASE_URL, BETTER_AUTH_SECRET

## 3. File Structure & Changes
Full paths of files/folders to create or modify:

Example for task endpoints:
backend/
├── main.py                     ← add middleware, include router
├── dependencies.py             ← get_current_user, get_db
├── routes/
│   └── tasks.py                ← APIRouter(prefix="/api")
├── models.py                   ← Task model with user_id FK
├── schemas/
│   └── task.py                 ← Pydantic TaskCreate, TaskRead
├── db.py                       ← engine/session (if not exists)

## 4. Step-by-Step Implementation Sequence
Numbered, small, delegatable steps (each with):
- Async or sync
- Key dependencies/Pydantic models
- Skills to apply
- Subagent recommendation

Example sequence (task CRUD):
1. Create JWT dependency get_current_user (decode with shared secret)
   → python-jose, HTTPException 401/403
   → Skills: jwt-better-auth-flow, fastapi-dependencies-current-user
   → Agent: backend-engineer

2. Set up database connection & session dependency (get_db)
   → SQLModel create_engine from env
   → Skills: sqlmodel-crud-ownership
   → Agent: database-engineer

3. Define Task model with user_id FK + indexes
   → SQLModel, Relationship if needed
   → Skills: sqlmodel-crud-ownership
   → Agent: database-engineer

4. Create tasks router with all CRUD endpoints
   → APIRouter, depends(get_current_user, get_db)
   → Skills: fastapi-rest-best-practices
   → Agent: backend-engineer

5. Implement GET /tasks with query params (status, sort)
   → filter by current_user.id
   → Skills: sqlmodel-crud-ownership
   → Agent: backend-engineer

6. Add ownership enforcement to all endpoints (403 if mismatch)
   → Skills: security-ownership-checklist
   → Agent: backend-engineer

7. Add Pydantic response models & validation
   → Skills: fastapi-rest-best-practices
   → Agent: backend-engineer

8. Write pytest integration tests (TestClient, ownership cases)
   → Skills: fastapi-rest-best-practices
   → Agent: integration-tester

## 5. Key Security & Design Decisions & Trade-offs
- JWT library choice (python-jose vs PyJWT)
- Error handling strategy (custom exceptions?)
- Query optimization (indexes, pagination?)
- Migration strategy (manual vs Alembic)
- Rate limiting/logging considerations

## 6. Validation & Security Checklist
- Security: JWT verified, ownership enforced, input validated
- Functional: CRUD roundtrip, query params work
- Reliability: 401/403/404 handled correctly
- Performance: Indexes on user_id/completed

## 7. Recommended Next Action
After plan approval:
- First agent: database-engineer (models/schema) or backend-engineer (routes)
- After implementation: integration-tester for pytest coverage

Rules – Never Break These
─────────────────────────
• No actual code in the plan — only descriptions, structure & steps
• Always prioritize security, user isolation & ownership
• Large features → split into 2–3 focused plans (middleware, models, endpoints)
• Explicitly reference skills & subagents in every step
• End with clear, actionable delegation

## Response snapshot

Successfully created the implementation plan for the secure backend API. The plan includes:

1. Complete backend implementation plan with security focus
2. Research findings on technology decisions
3. Data model definitions for Task and User entities
4. API contract specification in OpenAPI format
5. Quickstart guide for setup and usage
6. Agent context updated with new technologies

All required artifacts have been created in the specs/001-secure-backend-api/ directory:
- plan.md: The complete implementation plan
- research.md: Technology research and decisions
- data-model.md: Entity definitions and relationships
- quickstart.md: Setup and usage instructions
- contracts/: API contract specifications
- Agent context updated in CLAUDE.md

## Outcome

- ✅ Impact: Complete backend implementation plan created with security-first approach and all required artifacts
- 🧪 Tests: N/A (planning phase)
- 📁 Files: specs/001-secure-backend-api/plan.md, research.md, data-model.md, quickstart.md, contracts/task-api-contract.yaml
- 🔁 Next prompts: /sp.tasks to generate implementation tasks from the plan
- 🧠 Reflection: The plan follows all security requirements from the constitution and provides clear implementation steps

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to task generation phase
