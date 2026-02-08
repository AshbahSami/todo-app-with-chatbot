# Quickstart Guide: Secure Backend API

## Overview
This feature implements a secure, professional backend API for the hackathon-todo application using FastAPI, with emphasis on JWT verification, user isolation, and secure REST endpoints.

## Key Features
- JWT-based authentication and authorization
- User-isolated task management
- Full CRUD operations for tasks
- Task completion toggling
- Filtering and sorting capabilities
- Input validation and error handling

## Architecture
- **Framework**: FastAPI (async-first)
- **Database**: SQLModel with Neon Serverless PostgreSQL
- **Authentication**: Stateless JWT tokens
- **Security**: User ownership enforcement on all operations

## Getting Started

### Prerequisites
- Python 3.11+
- FastAPI
- SQLModel
- python-jose[cryptography]
- Neon PostgreSQL connection

### Environment Variables
- `DATABASE_URL`: Connection string for Neon PostgreSQL
- `BETTER_AUTH_SECRET`: Secret key for JWT verification

### Core Endpoints
- `GET /api/{user_id}/tasks` - List user's tasks
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion status

## Security Model
All operations enforce user isolation by:
1. Verifying JWT tokens on every request
2. Matching the {user_id} in the URL with the JWT claims
3. Filtering database queries by current_user.id
4. Returning 403 Forbidden for unauthorized access attempts

## Implementation Notes
- All endpoints require JWT token in Authorization header
- User ID in path must match JWT token's user ID
- All database queries filtered by user_id for ownership enforcement
- Input validation with Pydantic models
- Async/await for optimal performance