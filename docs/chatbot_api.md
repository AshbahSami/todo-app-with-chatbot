# Todo AI Chatbot API Documentation

## Overview
The Todo AI Chatbot feature allows users to manage their tasks using natural language commands through a conversational interface. The system leverages Google's Gemini API to interpret user input and perform appropriate task management operations.

## Authentication
All chat endpoints require JWT authentication. The user ID in the path must match the authenticated user's ID from the JWT token.

## API Endpoints

### POST `/api/{user_id}/chat`

Creates a new chat message and processes it through the AI agent.

#### Parameters
- `user_id` (path): The ID of the user making the request (must match JWT)
- `conversation_id` (query, optional): Existing conversation ID to continue a conversation

#### Request Body
```json
{
  "message": "Natural language command (e.g., 'add task Buy groceries')"
}
```

#### Response
```json
{
  "response": "AI's response to the user",
  "conversation_id": "Unique identifier for the conversation"
}
```

#### Example Requests
- `"message": "add task Buy groceries"` - Creates a new task titled "Buy groceries"
- `"message": "show pending tasks"` - Lists all incomplete tasks
- `"message": "mark task 3 done"` - Marks the third task as completed
- `"message": "delete the old meeting"` - Deletes a task containing "old meeting"

## Supported Commands

### Task Management
- **Add tasks**: "add task [title]", "create task [title]", "make task [title]"
- **List tasks**: "show tasks", "list tasks", "view my tasks"
- **Complete tasks**: "complete task [id]", "finish task [id]", "mark task [id] done"
- **Update tasks**: "update task [id] [new title]", "change task [id] title to [new title]"
- **Delete tasks**: "delete task [id]", "remove task [id]"

## Conversation Continuity
- Conversations are automatically assigned a unique ID
- Include the `conversation_id` parameter to continue an existing conversation
- Conversation history is persisted in the database
- Conversations are automatically cleaned up after 30 days of inactivity

## Security Features
- User isolation: Users can only access their own conversations and tasks
- JWT token validation on all requests
- User ID path parameter verification
- Input sanitization and validation
- Automatic cleanup of expired conversations

## Error Handling
- Returns appropriate HTTP status codes (401, 403, 422, etc.)
- Informative error messages for invalid inputs
- Graceful handling of non-existent tasks
- Session expiration detection