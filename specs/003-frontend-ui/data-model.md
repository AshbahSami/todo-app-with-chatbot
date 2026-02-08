# Data Model: Frontend Premium UI Components

## UI Component Entities

### User Interface Components
- **Name**: User Interface Components
- **Fields**:
  - componentType: string (button, card, form, dialog, etc.)
  - variant: string (primary, secondary, destructive, etc.)
  - className: string (Tailwind classes)
  - props: Record<string, any> (component-specific properties)
- **Relationships**: Used by pages and layouts
- **Validation**: Must be valid shadcn/ui primitives

### Authentication Flow
- **Name**: Authentication Flow
- **Fields**:
  - currentPage: string (login, signup, forgot-password)
  - formData: Record<string, string> (email, password, name)
  - isValid: boolean (form validation status)
  - errorMessage: string | null (validation or server error)
  - isLoading: boolean (submitting state)
- **Relationships**: Connected to JWT token management
- **Validation**: Email format, password strength, required fields

### Task Display Elements
- **Name**: Task Display Elements
- **Fields**:
  - viewType: 'list' | 'grid' | 'card' (display format)
  - taskId: string (associated task ID)
  - title: string (display title)
  - status: string (pending, in-progress, completed)
  - priority: 'low' | 'medium' | 'high'
  - isLoading: boolean (loading state)
- **Relationships**: Connected to backend task data
- **Validation**: Title length 1-200 chars, valid status values

### Layout System
- **Name**: Layout System
- **Fields**:
  - layoutType: 'auth' | 'dashboard' | 'protected'
  - sidebarCollapsed: boolean (mobile sidebar state)
  - theme: 'light' | 'dark' | 'system'
  - breakpoint: 'mobile' | 'tablet' | 'desktop'
  - isAuthenticated: boolean (auth state)
- **Relationships**: Connected to authentication flow
- **Validation**: Valid layout types, proper auth state management

## State Management

### Global UI State
- **ProtectedRoute**: Manages access to protected pages
  - authenticated: boolean
  - redirectTo: string
  - loading: boolean

- **ThemeProvider**: Manages color scheme
  - theme: 'light' | 'dark' | 'system'
  - resolvedTheme: 'light' | 'dark'

- **ToastProvider**: Manages notifications
  - toasts: Array of toast objects
  - defaultDuration: number

## API Client Structure

### Centralized API Client
- **JWT Management**:
  - token: string | null
  - refreshToken: string | null
  - tokenExpiry: Date | null
  - isAuthenticated: boolean

- **Request Handling**:
  - baseURL: string
  - headers: Record<string, string>
  - interceptors: Request/Response handlers

## Validation Rules

### Form Validation
- Email: Must match email format pattern
- Password: Minimum 8 characters, with complexity requirements
- Name: Optional, max 100 characters
- Required fields: Cannot be empty or whitespace only

### UI Validation
- Component props: Must match shadcn/ui interface
- Class names: Must be valid Tailwind CSS classes
- Accessibility props: Required for interactive elements
- Theme consistency: Across all components

## State Transitions

### Authentication State Transitions
- Unauthenticated → Authenticating → Authenticated → Session Expired → Unauthenticated
- Login Form → Submitting → Success/Failure → Redirect

### Layout State Transitions
- Loading → Auth Check → Protected/Dashboard → Theme Change → Updated UI
- Mobile View → Sidebar Toggle → Expanded/Collapsed → Updated Layout