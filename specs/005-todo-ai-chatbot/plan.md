# Implementation Plan: Todo AI Chatbot

**Branch**: `005-todo-ai-chatbot` | **Date**: 2026-02-02 | **Spec**: @specs/005-todo-ai-chatbot/spec.md
**Input**: Feature specification from `/specs/005-todo-ai-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of a natural-language AI chatbot for the multi-user todo application. The system will allow users to manage their tasks through conversational messages, leveraging a stateless API endpoint that connects to a Google Gemini-powered agent. The agent will interact with the system through secure MCP tools that enforce user ownership, ensuring complete data isolation. The solution includes new Conversation and Message models for persisting chat history, a dedicated chat API endpoint, and a frontend chat interface integrated into the existing dashboard.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11 (backend), TypeScript strict mode (frontend)
**Primary Dependencies**: FastAPI, SQLModel, Pydantic v2, google-generativeai, Next.js 16+
**Storage**: Neon Serverless PostgreSQL via DATABASE_URL
**Testing**: pytest (backend), Playwright (frontend)
**Target Platform**: Web application (Linux server + browser)
**Project Type**: Web (frontend + backend)
**Performance Goals**: 95% of user queries respond within 3 seconds for up to 100 concurrent users; 99% respond within 5 seconds
**Constraints**: <200ms p95 for internal operations, JWT authentication required for all endpoints, user data isolation enforced
**Scale/Scope**: 100 concurrent users, multi-user environment with full data isolation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [X] EVERY API endpoint (including /api/{user_id}/chat) verifies JWT token via shared BETTER_AUTH_SECRET
- [X] EVERY task / conversation / message operation filters by authenticated user_id (from decoded JWT)
- [X] Path parameter {user_id} matches decoded JWT user id → else 403 Forbidden
- [X] No task / conversation / message belonging to user A is visible, modified or deleted by user B
- [X] Return 401 Unauthorized on missing/invalid/expired/malformed token
- [X] Never store or log JWT tokens or secrets
- [X] Input validation: title 1–200 chars, description ≤1000 chars, always sanitize
- [X] Every MCP tool call enforces user_id ownership check
- [X] Frontend code changes only inside /frontend/
- [X] Backend code changes only inside /backend/
- [X] Database models/connections only in /backend/models.py & db.py
- [X] API base path: /api/
- [X] Task endpoints include user_id in path: /api/{user_id}/tasks/...
- [X] Chat endpoint: /api/{user_id}/chat (POST) – stateless, history in DB
- [X] Use dependency injection for current_user (decode JWT → get user)
- [X] Next.js: Server Components default, 'use client' only for interactivity
- [X] MCP tools live in backend/mcp/tools.py
- [X] Agent configuration & prompt in backend/agents/
- [X] No direct DB access by LLM agent - only through MCP tools
- [X] LLM prompts are versioned / documented in specs or comments
- [X] Agent prefers tool calls over hallucinated actions

## Project Structure

### Documentation (this feature)

```text
specs/005-todo-ai-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── mcp/                    # Phase III: MCP server & tools
│   ├── __init__.py
│   ├── tools.py            # Secure MCP tools (add_task, list_tasks, etc.)
│   └── utils.py            # Helper functions for tools
├── agents/                 # Phase III: LLM agent logic & configuration
│   ├── __init__.py
│   ├── chat_agent.py       # Main agent logic
│   ├── system_prompt.py    # Agent system prompt
│   └── runner.py           # Agent execution runner
├── routes/
│   ├── __init__.py
│   ├── chat.py             # Conversational endpoint
│   └── auth.py             # Existing auth routes
├── models.py               # Existing Task model + new Conversation/Message models
├── dependencies.py         # JWT verification dependency
└── main.py                 # Application entry point

frontend/
├── pages/
│   └── dashboard.js        # Updated with chat interface
├── components/
│   └── chat/
│       ├── ChatInterface.tsx  # Chat UI component
│       ├── MessageBubble.tsx  # Individual message display
│       └── MessageInput.tsx   # Input for chat messages
└── lib/
    └── api.ts              # Updated with chat API functions
```

**Structure Decision**: Web application with separate frontend (Next.js) and backend (FastAPI) components. Backend includes new directories for MCP tools and AI agent logic as required by Phase III constitution.

## High-Level Architecture Diagram (text-based)

```
User Chat Input
       ↓
Frontend Chat UI
       ↓
HTTP POST /api/{user_id}/chat
       ↓
FastAPI JWT Verification (dependencies.py)
       ↓
Load Conversation History from DB
       ↓
Google Gemini Agent (agents/chat_agent.py)
       ↓
MCP Tools (mcp/tools.py) - with user_id checks
       ↓
Database Operations (Task/Conversation/Message)
       ↓
Agent Response Processing
       ↓
Return JSON Response
       ↓
Frontend Chat Display
```

## Phased Task Breakdown (suggested phases)

### Phase 0: Research & Decisions (if needed)
- Research Google Gemini API integration patterns with FastAPI [S]
- Evaluate chat UI component libraries vs custom implementation [S]
- Determine conversation history truncation strategy for performance [S]

### Phase 1: Database & Models
- Extend models.py to include Conversation and Message models [M]
  - Primary agent: conversation-model-engineer
  - Reference: secure-tool-ownership skill
- Add indexes for user_id, conversation_id, and timestamps [S]
  - Primary agent: database-engineer
- Update existing Task model with any needed indexes [S]
  - Primary agent: database-engineer

### Phase 2: MCP Tools
- Create backend/mcp/tools.py with secure tool implementations [L]
  - Primary agent: mcp-tool-engineer
  - Skills: mcp-tool-creation, secure-tool-ownership
- Implement add_task, list_tasks, complete_task, delete_task, update_task tools [L]
  - Primary agent: mcp-tool-engineer
  - All tools enforce user_id ownership checks
- Add error handling and validation to all tools [M]
  - Primary agent: mcp-tool-engineer

### Phase 3: LLM Agent & Prompt
- Create backend/agents/ directory and core agent files [M]
  - Primary agent: ai-agent-engineer
  - Skills: agent-prompt-patterns
- Implement Google Gemini integration [M]
  - Primary agent: ai-agent-engineer
- Design system prompt with safety guidelines and confirmation style [M]
  - Primary agent: ai-agent-engineer
  - Skills: agent-prompt-patterns
- Implement tool calling and response formatting logic [M]
  - Primary agent: ai-agent-engineer

### Phase 4: Chat API Endpoint
- Create POST /api/{user_id}/chat endpoint [M]
  - Primary agent: chat-api-engineer
  - Skills: chatbot-conversation-flow, secure-tool-ownership
- Implement JWT verification and user_id matching [M]
  - Primary agent: chat-api-engineer
- Add conversation history loading/saving logic [M]
  - Primary agent: chat-api-engineer
- Implement error handling and validation [S]
  - Primary agent: chat-api-engineer

### Phase 5: Frontend Chat Interface
- Create chat UI components in frontend/components/chat/ [L]
  - Primary agent: frontend-engineer
- Integrate chat interface into existing dashboard [M]
  - Primary agent: frontend-engineer
- Implement real-time messaging with loading states [M]
  - Primary agent: frontend-engineer
- Add proper authentication headers to API calls [S]
  - Primary agent: frontend-engineer

### Phase 6: Integration & Polish
- End-to-end testing of chat functionality [M]
  - Primary agent: integration-tester
- Performance testing and optimization [M]
  - Primary agent: integration-tester
- Security testing for user isolation [M]
  - Primary agent: integration-tester
- Error handling refinement [S]
  - Primary agent: backend-engineer and frontend-engineer

## Agent & Skill Assignment Table (very important – include this)

| Phase / Area                  | Primary Agent                     | Supporting Agents                     | Skills to Load / Enforce                          |
|-------------------------------|-----------------------------------|---------------------------------------|----------------------------------------------------|
| Database models               | conversation-model-engineer       | database-engineer                     | secure-tool-ownership                              |
| MCP tools definition & impl   | mcp-tool-engineer                 | backend-engineer                      | mcp-tool-creation, secure-tool-ownership           |
| Agent prompt & behavior       | ai-agent-engineer                 | -                                     | agent-prompt-patterns                              |
| Chat API endpoint             | chat-api-engineer                 | backend-engineer                      | chatbot-conversation-flow, secure-tool-ownership   |
| Frontend chat UI              | frontend-engineer                 | -                                     | -                                                  |
| Testing strategy              | integration-tester                | -                                     | -                                                  |

## Key Architectural Decisions / Trade-offs (list at least 3–5)
- **Stateless server vs stateful → why DB persistence was chosen**: Server statelessness enables horizontal scaling and resilience to server restarts. Storing conversation history in the database ensures continuity across server restarts and multiple server instances while maintaining user isolation.

- **MCP tools vs direct function calling → security & standardization**: MCP tools provide a standardized interface for the AI agent to interact with the system while enforcing security checks. This approach prevents the agent from directly accessing the database and ensures all operations go through proper validation and user ownership checks.

- **Google Gemini API vs other orchestration → rationale**: Google's Gemini API provides reliable natural language processing capabilities with good documentation and support. It aligns with the project's requirements for processing natural language commands into task management operations.

- **Chat UI: Custom component vs ChatKit → pros/cons**: Custom components provide better integration with the existing UI design and specific functionality tailored to the todo app's needs. While ChatKit might offer faster implementation, custom components ensure consistency with the existing design system and better user experience.

- **History truncation strategy (MVP vs future)**: MVP approach stores all conversation history indefinitely (until automatic cleanup after 30 days) to keep implementation simple. Future optimization could implement sliding window context management to maintain performance with long conversations.

## Non-Functional Considerations
- **Performance targets for chat response (<3s)**: 95% of responses within 3 seconds for up to 100 concurrent users, 99% within 5 seconds
- **Rate limiting thoughts**: Implement per-user rate limiting on the chat endpoint to prevent abuse, considering that AI API calls can be costly
- **Observability (logging agent decisions, tool calls)**: Log agent decisions and tool calls (without sensitive data) for debugging and monitoring, while ensuring no PII is stored in logs
- **Scalability notes**: Stateless design allows horizontal scaling; database queries should be optimized with proper indexing; consider caching for frequently accessed data; MCP tools should be designed to handle concurrent requests efficiently
