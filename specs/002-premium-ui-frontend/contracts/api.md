# API Contracts: Premium Professional Frontend UI

## Authentication Endpoints

### POST /api/auth/signup
**Description**: Create new user account
**Request Body**:
```json
{
  "email": "string (valid email format)",
  "password": "string (min 8 characters)",
  "name": "string (optional)"
}
```
**Responses**:
- 201: `{ "success": true, "token": "jwt_token", "user": { "id": "string", "email": "string" } }`
- 400: `{ "error": "validation_error", "details": "..." }`
- 409: `{ "error": "user_exists" }`

### POST /api/auth/login
**Description**: Authenticate user and return JWT token
**Request Body**:
```json
{
  "email": "string (valid email format)",
  "password": "string"
}
```
**Responses**:
- 200: `{ "success": true, "token": "jwt_token", "user": { "id": "string", "email": "string" } }`
- 400: `{ "error": "validation_error", "details": "..." }`
- 401: `{ "error": "invalid_credentials" }`

## Task Management Endpoints

### GET /api/{user_id}/tasks
**Description**: Retrieve all tasks for authenticated user
**Headers**: `Authorization: Bearer {jwt_token}`
**Parameters**: `user_id` (from JWT payload, validated in path)
**Responses**:
- 200: `{ "tasks": [{ "id": "string", "title": "string", "description": "string", "completed": "boolean", "createdAt": "timestamp", "updatedAt": "timestamp" }] }`
- 401: `{ "error": "unauthorized" }`
- 403: `{ "error": "forbidden" }`

### POST /api/{user_id}/tasks
**Description**: Create new task for authenticated user
**Headers**: `Authorization: Bearer {jwt_token}`
**Parameters**: `user_id` (from JWT payload, validated in path)
**Request Body**:
```json
{
  "title": "string (1-200 chars)",
  "description": "string (≤1000 chars)",
  "completed": "boolean (default: false)"
}
```
**Responses**:
- 201: `{ "task": { "id": "string", "title": "string", "description": "string", "completed": "boolean", "createdAt": "timestamp", "updatedAt": "timestamp", "userId": "string" } }`
- 400: `{ "error": "validation_error", "details": "..." }`
- 401: `{ "error": "unauthorized" }`
- 403: `{ "error": "forbidden" }`

### PUT /api/{user_id}/tasks/{task_id}
**Description**: Update existing task for authenticated user
**Headers**: `Authorization: Bearer {jwt_token}`
**Parameters**: `user_id`, `task_id`
**Request Body**:
```json
{
  "title": "string (optional)",
  "description": "string (optional)",
  "completed": "boolean (optional)"
}
```
**Responses**:
- 200: `{ "task": { "id": "string", "title": "string", "description": "string", "completed": "boolean", "createdAt": "timestamp", "updatedAt": "timestamp", "userId": "string" } }`
- 400: `{ "error": "validation_error", "details": "..." }`
- 401: `{ "error": "unauthorized" }`
- 403: `{ "error": "forbidden" }`
- 404: `{ "error": "task_not_found" }`

### DELETE /api/{user_id}/tasks/{task_id}
**Description**: Delete task for authenticated user
**Headers**: `Authorization: Bearer {jwt_token}`
**Parameters**: `user_id`, `task_id`
**Responses**:
- 200: `{ "success": true }`
- 401: `{ "error": "unauthorized" }`
- 403: `{ "error": "forbidden" }`
- 404: `{ "error": "task_not_found" }`

### GET /api/{user_id}/tasks/{task_id}
**Description**: Get specific task for authenticated user
**Headers**: `Authorization: Bearer {jwt_token}`
**Parameters**: `user_id`, `task_id`
**Responses**:
- 200: `{ "task": { "id": "string", "title": "string", "description": "string", "completed": "boolean", "createdAt": "timestamp", "updatedAt": "timestamp", "userId": "string" } }`
- 401: `{ "error": "unauthorized" }`
- 403: `{ "error": "forbidden" }`
- 404: `{ "error": "task_not_found" }`