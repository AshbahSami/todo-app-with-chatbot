# Data Model: Secure Task Management API

## Entity: Task
- **Fields**:
  - id: Integer (primary key, auto-generated)
  - title: String (1-200 characters, required)
  - description: String (0-1000 characters, optional)
  - completed: Boolean (default: false)
  - user_id: String (foreign key to user, required for ownership)
  - created_at: DateTime (auto-generated, timezone-aware)
  - updated_at: DateTime (auto-generated, updated on change)

- **Validation rules**:
  - title must be 1-200 characters
  - description must be ≤1000 characters
  - user_id must match authenticated user's ID for all operations
  - completed defaults to false

- **Relationships**:
  - Belongs to User (via user_id foreign key)

## Entity: User
- **Fields**:
  - id: String (primary key, from JWT token)
  - email: String (unique)

- **Relationships**:
  - Has many Tasks (one-to-many with Task.user_id)

## State Transitions
- Task.completed: false ↔ true (toggled via PATCH /complete endpoint)

## Indexes Required
- tasks.user_id (for ownership filtering performance)
- tasks.completed (for status-based queries)
- tasks.created_at (for sorting by creation date)