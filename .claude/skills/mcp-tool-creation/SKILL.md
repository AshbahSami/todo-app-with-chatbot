---
name: mcp-tool-creation
description: Use when creating, modifying or documenting MCP tools for LLM agents (add_task, list_tasks, complete_task, delete_task, update_task etc.). Enforces consistent schema, strong ownership checks, error handling and example I/O. Load automatically when user or agent mentions "MCP tool", "tool definition", "add_task tool" or similar.
---

# MCP Tool Creation Skill

## When to use this skill
- Creating a new MCP-compatible tool
- Refactoring / improving existing tool definitions
- Writing tool parameter schemas, return formats, examples
- Ensuring user_id ownership enforcement in every tool
- Documenting tools in spec.md or OpenAPI-like format

## Core Rules (always follow)

1. Every tool MUST have:
   - name (snake_case)
   - description (clear purpose + when to call)
   - parameters (JSON schema style: type, required, description)
   - returns (consistent shape: {status, message?, data?})

2. Security must-have:
   - First parameter is always user_id: string, required
   - Every DB operation MUST filter WHERE user_id = :user_id
   - Return 403-style error if ownership violation attempted

3. Preferred return shape (even on error):
   ```json
   {
     "status": "created" | "updated" | "completed" | "deleted" | "listed" | "error",
     "message": "optional human readable reason",
     "data": { ... } or null
   }