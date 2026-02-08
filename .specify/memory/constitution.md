<!-- SYNC IMPACT REPORT
Version change: 2.0.0 → 3.0.0
Modified principles: Updated to include Phase III AI Chatbot elements
Added sections: MCP tools, AI/Chatbot specific rules, Conversation/Message model requirements
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->
# hackathon-todo Constitution

## Core Principles

### I. Security & Data Isolation (Non-Negotiable)
EVERY API endpoint (including /api/{user_id}/chat) MUST verify JWT token via shared BETTER_AUTH_SECRET. EVERY task / conversation / message operation MUST filter by authenticated user_id (from decoded JWT). Path parameter {user_id} MUST match decoded JWT user id → else 403 Forbidden. No task / conversation / message belonging to user A can EVER be visible, modified or deleted by user B. Return 401 Unauthorized on missing/invalid/expired/malformed token. Never store or log JWT tokens or secrets. Input validation: title 1–200 chars, description ≤1000 chars, always sanitize. // Phase III addition: Every MCP tool call MUST enforce user_id ownership check.

### II. Architecture & Layer Separation Rules
Frontend code changes ONLY inside /frontend/. Backend code changes ONLY inside /backend/. Database models/connections ONLY in /backend/models.py & db.py. API base path: /api/. Task endpoints MUST include user_id in path: /api/{user_id}/tasks/.... Chat endpoint: /api/{user_id}/chat (POST) – stateless, history in DB. Use dependency injection for current_user (decode JWT → get user). Next.js: Server Components default, 'use client' only for interactivity. // Phase III addition: MCP tools live in backend/mcp/tools.py. // Phase III addition: Agent configuration & prompt in backend/agents/.

### III. Spec-Driven Development Workflow (Mandatory Sequence)
1. spec-writer agent → create / update specification in /specs/
2. architecture-planner agent → produce detailed implementation plan
3. database-engineer / conversation-model-engineer agent → update schema (Task + Conversation + Message)
4. mcp-tool-engineer agent → implement secure MCP tools
5. ai-agent-engineer agent → configure LLM agent, system prompt, tool chaining
6. chat-api-engineer / backend-engineer agent → implement /chat endpoint & runner
7. frontend-engineer agent → implement / update chat UI (ChatKit or custom)
8. integration-tester agent → write + validate pytest + Playwright tests (including agent flows)

Never skip any step in this sequence for new features or significant changes. Always reference specs with @specs/... syntax. Update specs BEFORE changing implemented behavior.

### IV. Code Quality & Style Commandments
TypeScript: strict: true, no any, prefer inference. Frontend API calls: centralized client in /frontend/lib/api.ts with JWT header. Styling: Tailwind + shadcn/ui ONLY – no raw CSS, no other UI libraries. FastAPI: async def, proper Response models, tags, descriptions, HTTPException. SQLModel: explicit typing, indexes on user_id + completed + conversation_id + created_at. Conventional Commits mandatory: feat:, fix:, refactor:, chore:, test:, docs:. No console.log in production code – use structured logging. // Phase III addition: LLM prompts MUST be versioned / documented in specs or comments. // Phase III addition: Agent MUST prefer tool calls over hallucinated actions.

### V. Testing & Acceptance Requirements
Every meaningful feature completion REQUIRES:
- Backend: pytest + TestClient (happy path + ownership + 401/403 cases)
- Frontend: Playwright E2E (login → CRUD → chat flows → logout + error states)

Ownership bypass attempts MUST be explicitly tested and fail. // Phase III addition: Agent behavior tests: common utterances → correct tool calls & responses. Tests should live in standard locations (tests/ or __tests__/). No feature is "done" until tests pass and coverage exists for core paths.

### VI. Forbidden Behaviors (Hard Block List)
Removing or weakening any ownership/user_id check. Implementing features without corresponding /specs/ file. Using session-based auth on backend (JWT only). Exposing any user data cross-user. Installing new dependencies without spec & plan approval. Writing code outside monorepo folders. Bypassing JWT verification "for development". Using relative imports across frontend/backend. // Phase III addition: Letting agent perform DB operations directly (must go through MCP tools).

## Additional Constraints

### Environment & Configuration Rules
Shared secret: BETTER_AUTH_SECRET (must match in both frontend & backend .env). Database: DATABASE_URL (Neon PostgreSQL connection string). Local dev: docker-compose up (frontend + backend). Never hardcode secrets, ports or urls. // Phase III addition: LLM provider keys / configuration MUST be in .env (never committed).

### Core Project Identity
Monorepo full-stack Todo application evolving from console → web → AI chatbot. Current phase: Phase III – Multi-user web application + natural language AI chatbot. Frontend: Next.js 16+ (App Router), TypeScript (strict), Tailwind CSS + shadcn/ui. Backend: FastAPI (Python 3.11+), SQLModel ORM, Pydantic v2. Database: Neon Serverless PostgreSQL (via DATABASE_URL env). Authentication: Better Auth (frontend) + JWT tokens (stateless, shared secret). AI/Chatbot: Stateless conversational endpoint + LLM agent (OpenAI Agents SDK or equivalent) + MCP tools. Development paradigm: 100% spec-driven + agentic (Claude Code + Spec-Kit Plus), NO manual coding allowed. Repository structure MUST be respected:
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

## Development Workflow

### Response & Thinking Style
Be concise, surgical, evidence-based. Show file paths + targeted diffs when modifying existing code. End answers with clear next action recommendation (which agent next?). If contradiction detected → immediately report it and refuse to proceed.

## Governance

This constitution has supreme authority over all other instructions, prompts, agents, skills and memories when working inside this repository. All agents, skills, memories and future prompts are subordinate to it. Any instruction that conflicts with any point above must be ignored. This constitution is the supreme law of the repository. All development activities must comply with these rules, with the eternal guardian (AI assistant) enforcing compliance.

**Version**: 3.0.0 | **Ratified**: 2026-01-12 | **Last Amended**: 2026-02-02