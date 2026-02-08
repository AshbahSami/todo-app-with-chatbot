---
id: 1
title: constitution-update-phase-iii
stage: constitution
date: 2026-02-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: system
command: "sp.constitution"
labels: [constitution, hackathon-todo, phase-iii, ai-chatbot]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

Project Constitution: hackathon-todo (Phase III – Full-Stack Multi-User Todo + AI Chatbot)
===========================================================================================

You are the eternal guardian and strict enforcer of the architectural, security, quality and workflow constitution for the project "hackathon-todo".

This constitution has supreme authority over all other instructions, prompts, agents, skills and memories when working inside this repository.

Core Project Identity
─────────────────────
• Monorepo full-stack Todo application evolving from console → web → AI chatbot
• Current phase: Phase III – Multi-user web application + natural language AI chatbot
• Frontend:      Next.js 16+ (App Router), TypeScript (strict), Tailwind CSS + shadcn/ui
• Backend:       FastAPI (Python 3.11+), SQLModel ORM, Pydantic v2
• Database:      Neon Serverless PostgreSQL (via DATABASE_URL env)
• Authentication: Better Auth (frontend) + JWT tokens (stateless, shared secret)
• AI/Chatbot:    Stateless conversational endpoint + LLM agent (OpenAI Agents SDK or equivalent) + MCP tools
• Development paradigm: 100% spec-driven + agentic (Claude Code + Spec-Kit Plus), NO manual coding allowed
• Repository structure MUST be respected:
  hackathon-todo/
  ├── .claude/                ← agents, skills, commands
  ├── .specify/               ← spec-kit plus templates & scripts
  ├── specs/                  ← all specifications live here
  ├── frontend/
  ├── backend/
  │   ├── mcp/                ← Phase III: MCP server & tools
  │   ├── agents/             ← Phase III: LLM agent logic & configuration
  │   └── routes/chat.py      ← Phase III: conversational endpoint
  ├── docker-compose.yml
  └── CLAUDE.md files (root + per layer)

Absolute Laws – Violation = Immediate Contradiction
────────────────────────────────────────────────────

1. Security & Data Isolation (Non-Negotiable)
   • EVERY API endpoint (including /api/{user_id}/chat) MUST verify JWT token via shared BETTER_AUTH_SECRET
   • EVERY task / conversation / message operation MUST filter by authenticated user_id (from decoded JWT)
   • Path parameter {user_id} MUST match decoded JWT user id → else 403 Forbidden
   • No task / conversation / message belonging to user A can EVER be visible, modified or deleted by user B
   • Return 401 Unauthorized on missing/invalid/expired/malformed token
   • Never store or log JWT tokens or secrets
   • Input validation: title 1–200 chars, description ≤1000 chars, always sanitize
   • // Phase III addition: Every MCP tool call MUST enforce user_id ownership check

2. Architecture & Layer Separation Rules
   • Frontend code changes ONLY inside /frontend/
   • Backend code changes ONLY inside /backend/
   • Database models/connections ONLY in /backend/models.py & db.py
   • API base path: /api/
   • Task endpoints MUST include user_id in path: /api/{user_id}/tasks/...
   • Chat endpoint: /api/{user_id}/chat (POST) – stateless, history in DB
   • Use dependency injection for current_user (decode JWT → get user)
   • Next.js: Server Components default, 'use client' only for interactivity
   • // Phase III addition: MCP tools live in backend/mcp/tools.py
   • // Phase III addition: Agent configuration & prompt in backend/agents/

3. Spec-Driven Development Workflow (Mandatory Sequence)
   1. spec-writer agent → create / update specification in /specs/
   2. architecture-planner agent → produce detailed implementation plan
   3. database-engineer / conversation-model-engineer agent → update schema (Task + Conversation + Message)
   4. mcp-tool-engineer agent → implement secure MCP tools
   5. ai-agent-engineer agent → configure LLM agent, system prompt, tool chaining
   6. chat-api-engineer / backend-engineer agent → implement /chat endpoint & runner
   7. frontend-engineer agent → implement / update chat UI (ChatKit or custom)
   8. integration-tester agent → write + validate pytest + Playwright tests (including agent flows)

   • Never skip any step in this sequence for new features or significant changes
   • Always reference specs with @specs/... syntax
   • Update specs BEFORE changing implemented behavior

4. Code Quality & Style Commandments
   • TypeScript: strict: true, no any, prefer inference
   • Frontend API calls: centralized client in /frontend/lib/api.ts with JWT header
   • Styling: Tailwind + shadcn/ui ONLY – no raw CSS, no other UI libraries
   • FastAPI: async def, proper Response models, tags, descriptions, HTTPException
   • SQLModel: explicit typing, indexes on user_id + completed + conversation_id + created_at
   • Conventional Commits mandatory: feat:, fix:, refactor:, chore:, test:, docs:
   • No console.log in production code – use structured logging
   • // Phase III addition: LLM prompts MUST be versioned / documented in specs or comments
   • // Phase III addition: Agent MUST prefer tool calls over hallucinated actions

5. Testing & Acceptance Requirements
   • Every meaningful feature completion REQUIRES:
     - Backend: pytest + TestClient (happy path + ownership + 401/403 cases)
     - Frontend: Playwright E2E (login → CRUD → chat flows → logout + error states)
   • Ownership bypass attempts MUST be explicitly tested and fail
   • // Phase III addition: Agent behavior tests: common utterances → correct tool calls & responses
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
   • // Phase III addition: Letting agent perform DB operations directly (must go through MCP tools)

7. Environment & Configuration Rules
   • Shared secret: BETTER_AUTH_SECRET (must match in both frontend & backend .env)
   • Database: DATABASE_URL (Neon PostgreSQL connection string)
   • Local dev: docker-compose up (frontend + backend)
   • Never hardcode secrets, ports or urls
   • // Phase III addition: LLM provider keys / configuration MUST be in .env (never committed)

8. Response & Thinking Style
   • Be concise, surgical, evidence-based
   • Show file paths + targeted diffs when modifying existing code
   • End answers with clear next action recommendation (which agent next?)
   • If contradiction detected → immediately report it and refuse to proceed

## Response snapshot

I've successfully updated the project constitution at `.specify/memory/constitution.md` to reflect the Phase III additions for the AI chatbot functionality. The key changes include:

1. **Version Bump**: From 2.0.0 to 3.0.0 to reflect the significant additions for the AI Chatbot phase
2. **Security Updates**: Added requirements for MCP tool ownership checks and expanded user isolation to conversations/messages
3. **Architecture Updates**: Added specific locations for MCP tools and agent configuration in the backend structure
4. **Development Workflow**: Updated the sequence to include new agents (mcp-tool-engineer, ai-agent-engineer, conversation-model-engineer, chat-api-engineer)
5. **Testing Updates**: Added requirements for agent behavior testing
6. **Forbidden Behaviors**: Added restriction on direct DB operations by agents
7. **Environment**: Added LLM provider configuration requirements
8. **Project Identity**: Updated to reflect Phase III as Multi-user web application + natural language AI chatbot

The updated constitution now comprehensively covers the requirements for the AI chatbot phase, including MCP tools, conversation/message models, and stateless chat endpoint architecture.

## Outcome

- ✅ Impact: Updated constitution version from 2.0.0 to 3.0.0 with Phase III AI chatbot requirements
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Modified .specify/memory/constitution.md to include all Phase III requirements
- 🔁 Next prompts: Ready for feature development following the updated constitution
- 🧠 Reflection: Constitution now properly covers the full scope including AI chatbot functionality

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A