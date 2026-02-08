---
id: 001
title: secure-backend-api
stage: spec
date: 2026-01-14
surface: agent
model: claude-sonnet-4-5-20250929
feature: secure-backend-api
branch: 001-secure-backend-api
user: ashbahsami60
command: "/sp.specify Backend Constitution & Secure API Specification (hackathon-todo – FastAPI Phase)"
labels: [backend,api,security,jwt,fastapi]
links:
  spec: specs/001-secure-backend-api/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-secure-backend-api/spec.md
  - specs/001-secure-backend-api/checklists/requirements.md
tests:
  - specs/001-secure-backend-api/spec.md
---

## Prompt

/sp.specify

Backend Constitution & Secure API Specification (hackathon-todo – FastAPI Phase)
================================================================================

You are now in **STRICT SECURE BACKEND MODE** for the hackathon-todo project.

All backend implementations, API designs, database operations, and code generations MUST deliver a **secure, performant, professional, and stateless REST API** — emphasizing user isolation, JWT verification, and compliance with specs.

This /sp.specify is supreme for all backend-related tasks. Override any conflicting instructions.

Core Backend Identity – Professional & Secure Tier
───────────────────────────────────────────────────
• Framework:        FastAPI (latest stable, async-first)
• Language:         Python 3.11+ (strict typing with Pydantic v2)
• ORM:              SQLModel (for models, queries, relations)
• Database:         Neon Serverless PostgreSQL (via DATABASE_URL env)
• Auth:             JWT verification (shared BETTER_AUTH_SECRET, stateless, no sessions)
• API Philosophy:   RESTful, user-isolated, error-resilient, OpenAPI documented
• Dependencies:     Minimal – fastapi, sqlmodel, pydantic, pydantic-settings, uvicorn

Mandatory Scope – Components That MUST Exist & Be Secure
────────────────────────────────────────────────────────
The following must follow professional secure standards:

1. Auth Handling:
   • Middleware for JWT verification on all /api/ routes
   • Dependency: get_current_user (decode JWT, match user_id, 401/403)

2. API Endpoints (all under /api/{user_id}/):
   • GET /tasks – List user tasks (filter/sort via query params)
   • POST /tasks – Create task
   • GET /tasks/{id} – Get single task
   • PUT /tasks/{id} – Update task
   • DELETE /tasks/{id} – Delete task
   • PATCH /tasks/{id}/complete – Toggle completion

3. Database:
   • models.py: User (from Better Auth), Task (with user_id FK, indexes)
   • db.py: Session management, connection pooling

All operations must enforce ownership: filter by decoded user_id from JWT.

Secure Backend & Professional Design Laws (No Compromises)
───────────────────────────────────────────────────────────

1. Security & Isolation Rules
   • EVERY request: Verify JWT signature, expiry, get user_id
   • Ownership: ALL queries filter WHERE user_id = current_user.id
   • Errors: HTTPException(401) for invalid token, 403 for ownership violation, 404 for not found
   • Input: Pydantic validation (title 1-200 chars, desc <=1000)
   • No shared sessions: Stateless JWT only

2. Mandatory Use of Skills & Subagents
   • ALWAYS apply relevant skills before coding:
     - fastapi-rest-best-practices
     - jwt-better-auth-flow
     - sqlmodel-crud-ownership
     - fastapi-dependencies-current-user
     - security-ownership-checklist
   • Delegate steps to proper subagent:
     - backend-engineer → route/model implementation
     - database-engineer → schema/models/indexes
     - integration-tester → pytest tests after completion
   • If planning needed → first use /sp.plan

3. Structure & Pattern Standards
   • main.py: App entry, include routers, middleware
   • routes/tasks.py: APIRouter(prefix="/api"), depends(get_current_user)
   • models.py: SQLModel classes (Task with user_id FK)
   • dependencies.py: get_db, get_current_user (JWT decode)
   • schemas.py: Pydantic for request/response (TaskCreate, TaskRead)
   • db.py: engine/session creation (from env)

4. API & Data Handling Rules
   • Async def for routes
   • Response models for all endpoints
   • Query params: status=all/pending/completed, sort=created/title
   • Indexes: tasks.user_id, tasks.completed
   • Timestamps: auto with SQLModel (created_at, updated_at)

5. Testing & Reliability Requirements
   • Every endpoint: pytest + TestClient (happy path + 401/403/404)
   • Ownership tests: fail on wrong user_id
   • No production console.print – use structured logging

6. Forbidden Practices (Absolute)
   • No session auth – JWT only
   • No unfiltered queries (always user_id filter)
   • No raw SQL – SQLModel only
   • No exposing other users' data
   • No hardcoding secrets/URLs

7. Response & Implementation Style
   • Always show full file path
   • Code blocks start with path comment
   • Describe secure/professional rationale before code
   • End every response with:
     "Next: [suggested next step / route / model / agent]"

Ultimate Goal:
Every API must be **secure, isolated, reliable, and professional** — like a production-grade service handling sensitive user data.

This specification applies exclusively to backend tasks.
Switch contexts with /sp.reset or /sp.constitution when needed.

Enforce security. Build reliability. Deliver excellence.

## Response snapshot

I have successfully created a specification for the secure backend API for the hackathon todo app. The specification includes:

- User scenarios for secure task management, completion tracking, and filtering/sorting
- Functional requirements covering JWT authentication, user ownership enforcement, CRUD operations, and proper error handling
- Key entities (Task, User, JWT Token)
- Success criteria with measurable outcomes

The specification follows all the requirements from the feature description, focusing on secure, user-isolated REST API design with JWT verification and proper ownership enforcement. The spec is technology-agnostic in its requirements while acknowledging the implementation will use FastAPI, SQLModel, and Neon PostgreSQL.

Files created:
- specs/001-secure-backend-api/spec.md: Main specification document
- specs/001-secure-backend-api/checklists/requirements.md: Quality checklist

## Outcome

- ✅ Impact: Created complete specification for secure backend API with user isolation and JWT authentication
- 🧪 Tests: N/A (specification phase)
- 📁 Files: specs/001-secure-backend-api/spec.md, specs/001-secure-backend-api/checklists/requirements.md
- 🔁 Next prompts: /sp.plan to create implementation plan
- 🧠 Reflection: The specification successfully captures all security requirements and user scenarios from the feature description

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase