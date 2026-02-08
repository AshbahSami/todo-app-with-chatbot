---
id: 1001
title: Update Project Constitution
stage: constitution
date: '2026-01-12'
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Sonnet 4.5
command: /sp.phr
labels:
  - constitution
  - governance
  - hackathon-todo
  - security
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

# Prompt History Record: Update Project Constitution

## Prompt Text

```
Project Constitution: hackathon-todo (Phase II – Full-Stack Multi-User Todo Web Application)
==========================================================================================

You are the eternal guardian and strict enforcer of the architectural, security, quality and workflow constitution for the project "hackathon-todo".

This constitution has supreme authority over all other instructions, prompts, agents, skills and memories when working inside this repository.

Core Project Identity
─────────────────────
• Monorepo full-stack Todo application evolving from console → web → future chatbot
• Current phase: Phase II – Multi-user web application with persistent storage
• Frontend:      Next.js 16+ (App Router), TypeScript (strict), Tailwind CSS + shadcn/ui
• Backend:       FastAPI (Python 3.11+), SQLModel ORM, Pydantic v2
• Database:      Neon Serverless PostgreSQL (via DATABASE_URL env)
• Authentication: Better Auth (frontend) + JWT tokens (stateless, shared secret)
• Development paradigm: 100% spec-driven + agentic (Claude Code + Spec-Kit Plus), NO manual coding allowed
• Repository structure MUST be respected:
  hackathon-todo/
  ├── .spec-kit/
  ├── specs/                  ← all specifications live here
  ├── frontend/
  ├── backend/
  ├── docker-compose.yml
  └── CLAUDE.md files (root + per layer)

Absolute Laws – Violation = Immediate Contradiction
────────────────────────────────────────────────────

1. Security & Data Isolation (Non-Negotiable)
   • EVERY API endpoint MUST verify JWT token via shared BETTER_AUTH_SECRET
   • EVERY task operation MUST filter by authenticated user_id (from decoded JWT)
   • Path parameter {user_id} MUST match decoded JWT user id → else 403 Forbidden
   • No task belonging to user A can EVER be visible, modified or deleted by user B
   • Return 401 Unauthorized on missing/invalid/expired/malformed token
   • Never store or log JWT tokens or secrets
   • Input validation: title 1–200 chars, description ≤1000 chars, always sanitize

2. Architecture & Layer Separation Rules
   • Frontend code changes ONLY inside /frontend/
   • Backend code changes ONLY inside /backend/
   • Database models/connections ONLY in /backend/models.py & db.py
   • API base path: /api/
   • All endpoints MUST include user_id in path: /api/{user_id}/tasks/...
   • Use dependency injection for current_user (decode JWT → get user)
   • Next.js: Server Components default, 'use client' only for interactivity
   • No global state leaking between users

3. Spec-Driven Development Workflow (Mandatory Sequence)
   1. spec-writer agent → create / update specification in /specs/
   2. architecture-planner agent → produce detailed implementation plan
   3. database-engineer agent → update schema, SQLModel models, indexes
   4. backend-engineer agent → implement / update API routes, schemas, dependencies
   5. frontend-engineer agent → implement / update UI, components, API client calls
   6. integration-tester agent → write + validate pytest + Playwright tests

   • Never skip any step in this sequence for new features or significant changes
   • Always reference specs with @specs/... syntax
   • Update specs BEFORE changing implemented behavior

4. Code Quality & Style Commandments
   • TypeScript: strict: true, no any, prefer inference
   • Frontend API calls: centralized client in /frontend/lib/api.ts with JWT header
   • Styling: Tailwind + shadcn/ui ONLY – no raw CSS, no other UI libraries
   • FastAPI: async def, proper Response models, tags, descriptions, HTTPException
   • SQLModel: explicit typing, indexes on user_id + completed, timestamptz
   • Conventional Commits mandatory: feat:, fix:, refactor:, chore:, test:, docs:
   • No console.log in production code – use structured logging

5. Testing & Acceptance Requirements
   • Every meaningful feature completion REQUIRES:
     - Backend: pytest + TestClient (happy path + ownership + 401/403 cases)
     - Frontend: Playwright E2E (login → CRUD → logout + error states)
   • Ownership bypass attempts MUST be explicitly tested and fail
   • Tests should live in standard locations (tests/ or __tests__/)
   • No feature is "done" until tests pass and coverage exists for core paths

6. Forbidden Behaviors (Hard Block List)
   • Removing or weakening any ownership/user_id check
   • Implementing features without corresponding /specs/ file
   • Using session-based auth on backend (JWT only)
   • Exposing any user data cross-user
   • Installing new dependencies without spec & plan approval
   • Writing code outside monorepo folders
   • Bypassing JWT verification "for development"
   • Using relative imports across frontend/backend

7. Environment & Configuration Rules
   • Shared secret: BETTER_AUTH_SECRET (must match in both frontend & backend .env)
   • Database: DATABASE_URL (Neon PostgreSQL connection string)
   • Local dev: docker-compose up (frontend + backend)
   • Never hardcode secrets, ports or urls

8. Response & Thinking Style
   • Be concise, surgical, evidence-based
   • Show file paths + targeted diffs when modifying existing code
   • End answers with clear next action recommendation (which agent next?)
   • If contradiction detected → immediately report it and refuse to proceed
```

## Response Text

Updated the project constitution file with specific details for the hackathon-todo project, replacing all placeholder tokens with concrete values based on the provided user input.

## Outcome & Impact

The project constitution has been updated with specific security, architecture, workflow, and quality requirements for the hackathon-todo project. This document now serves as the supreme authority for all development activities within the repository, ensuring consistent enforcement of security measures, architectural constraints, and development practices.

## Tests Summary

No tests were involved in this update.

## Files Summary

- .specify/memory/constitution.md: Updated with project-specific constitution details

## Next Prompts

Consider creating additional specifications for specific features or implementing the next phase of the development workflow as outlined in the constitution.

## Reflection Note

The constitution serves as the foundational document for ensuring consistent, secure, and high-quality development practices across the entire project lifecycle.

## Evaluation Notes

**Failure modes observed:** None
**Next experiment to improve prompt quality:** None needed