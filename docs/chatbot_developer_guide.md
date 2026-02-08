# Todo AI Chatbot Developer Guide

## Architecture Overview

The Todo AI Chatbot follows a layered architecture:

1. **API Layer** (`routes/chat.py`): Handles HTTP requests and authentication
2. **Service Layer** (`services/chat_service.py`): Coordinates between AI agent and MCP tools
3. **AI Agent Layer** (`agents/`): Interprets natural language and determines actions
4. **MCP Tools Layer** (`mcp/tools.py`): Performs database operations with user validation
5. **Data Layer** (`models.py`): Defines data structures and relationships

## Key Components

### MCP Tools
Located in `backend/mcp/tools.py`, these functions perform database operations:
- `add_task()`: Creates new tasks
- `list_tasks()`: Retrieves tasks for a user
- `complete_task()`: Marks tasks as completed
- `update_task()`: Modifies existing tasks
- `delete_task()`: Removes tasks
- `handle_ambiguous_task_reference()`: Resolves unclear task references

### AI Agent
The AI agent is implemented in:
- `agents/chat_agent.py`: Main agent logic with Google Gemini integration
- `agents/system_prompt.py`: System instructions for the AI
- `agents/runner.py`: Agent execution wrapper

### Data Models
Extended models in `backend/models.py`:
- `Conversation`: Tracks chat sessions
- `Message`: Stores individual chat messages
- Updated `Task` model with additional indexes
- `User` model with relationship to conversations

## Environment Variables
- `GOOGLE_GEMINI_API_KEY`: Google Gemini API key for AI functionality

## Security Measures
- JWT token validation on all endpoints
- User ID verification in path parameters
- Ownership checks for all data operations
- Input validation and sanitization
- Automatic cleanup of expired conversations

## Extending Functionality

### Adding New MCP Tools
1. Define the function in `mcp/tools.py`
2. Include proper user ownership validation
3. Add error handling and validation
4. Update the agent's system prompt if needed

### Enhancing AI Capabilities
1. Modify the system prompt in `agents/system_prompt.py`
2. Update the tool extraction logic in `agents/chat_agent.py`
3. Test with various natural language inputs

## Testing
- Unit tests in `backend/tests/test_chat.py`
- End-to-end testing of chat functionality
- User isolation validation
- Security testing for JWT and user access controls