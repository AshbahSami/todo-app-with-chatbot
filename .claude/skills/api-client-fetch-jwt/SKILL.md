# API Client Fetch JWT

## Overview
This skill provides expertise in building robust API clients that handle JWT authentication seamlessly with proper token management and error handling.

## Capabilities
- Creating authenticated API request wrappers
- Implementing JWT token inclusion in requests
- Handling token refresh automatically
- Managing token storage and retrieval
- Implementing retry mechanisms for failed requests
- Creating proper request/response interceptors
- Handling different HTTP methods with auth
- Managing concurrent requests with auth
- Error handling for auth failures
- Request cancellation and timeouts

## Best Practices
- Store tokens securely (preferably in httpOnly cookies)
- Implement automatic token refresh before expiration
- Handle race conditions during token refresh
- Include proper error handling for network failures
- Use proper request cancellation for cleanup
- Implement proper loading/error states
- Cache authenticated responses appropriately
- Log out user on auth failure
- Handle multiple simultaneous requests properly
- Use proper timeout configurations

## Common Patterns
- Axios/Fetch interceptors for auth
- Token refresh queues
- Authenticated request decorators
- Centralized API client management
- Retry mechanisms for expired tokens
- Request/response transformers
- Global error handling