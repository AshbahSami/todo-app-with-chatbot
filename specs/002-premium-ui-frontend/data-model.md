# Data Model: Premium Professional Frontend UI

## Entity: User Session
**Fields**:
- userId: string (from JWT payload)
- email: string (from JWT payload)
- expiresAt: Date (token expiration)
- token: string (JWT token)

**Validation rules**:
- Token must be valid JWT format
- Session must not be expired
- User must exist in database

**State transitions**:
- Unauthenticated → Authenticated (on successful login/signup)
- Authenticated → Unauthenticated (on logout/expiry)

## Entity: Task
**Fields**:
- id: string (unique identifier)
- title: string (1-200 characters)
- description: string (≤1000 characters)
- completed: boolean (default: false)
- createdAt: Date
- updatedAt: Date
- userId: string (foreign key to user)

**Validation rules**:
- Title must be 1-200 characters
- Description must be ≤1000 characters
- userId must match authenticated user

**State transitions**:
- Pending → Completed (on toggle complete)
- Completed → Pending (on toggle incomplete)

## Entity: Form State
**Fields**:
- formData: Record<string, any> (form field values)
- errors: Record<string, string[]> (validation errors)
- isValid: boolean
- isSubmitting: boolean
- submitSuccess: boolean
- submitError: string | null

**Validation rules**:
- Form data must pass Zod schema validation
- Email must be valid format
- Password must meet strength requirements

**State transitions**:
- Idle → Validating (on input change)
- Validating → Valid/Invalid (after validation)
- Valid → Submitting (on form submission)
- Submitting → Success/Error (after API call)