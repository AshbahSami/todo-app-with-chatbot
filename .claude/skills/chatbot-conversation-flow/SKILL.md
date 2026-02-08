---
name: chatbot-conversation-flow
description: Use when designing, debugging or explaining the end-to-end conversation flow of the stateless chatbot (receive message → load history → agent → save messages → respond). Helps maintain consistency in stateless architecture, history handling, error recovery. Load on mentions of "chat flow", "conversation cycle", "stateless chat", "/api/chat endpoint logic".
---

# Chatbot Conversation Flow Skill

## Stateless Request Lifecycle (must follow exactly)

1. Authenticate request (JWT → current_user)
2. Validate path user_id == current_user.id → 403 if mismatch
3. Get conversation_id from request (or create new)
4. Load message history for that conversation (ordered by created_at)
5. Append new user message to history
6. Persist user message to DB immediately
7. Run agent with full history + tools
8. Get assistant response + tool_calls metadata
9. Persist assistant message to DB
10. Return to client: {conversation_id, response, tool_calls?}

## Important Patterns

- NEVER keep state in memory — always reload from DB
- Use transaction when saving user + assistant messages
- If agent fails → save error message as assistant reply
- On new conversation: create Conversation row first

## Common Failure Modes & Recovery

- DB down → return 503 + "Sorry, try again soon"
- Invalid tool call → agent should catch & reply naturally
- Very long history → consider truncation strategy later (not MVP)

Use this skill when reviewing chat-api-engineer or integration tests.