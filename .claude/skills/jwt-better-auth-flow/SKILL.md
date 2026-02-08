# JWT Better Authentication Flow

## Overview
This skill provides expertise in implementing robust authentication flows using JWT (JSON Web Tokens) with enhanced security practices and better user experience.

## Capabilities
- Setting up JWT token generation and validation
- Implementing secure token storage strategies
- Creating refresh token mechanisms
- Handling token expiration and renewal
- Implementing secure login/logout flows
- Password hashing and verification
- Session management
- Multi-factor authentication integration
- OAuth integration with JWT
- Token blacklisting and rotation

## Best Practices
- Use strong secret keys for signing JWTs
- Implement short-lived access tokens with refresh tokens
- Secure token storage (httpOnly cookies vs localStorage)
- Proper token validation and verification
- Rate limiting for authentication endpoints
- Secure password hashing algorithms (bcrypt, Argon2)
- CSRF protection
- Proper error handling without leaking sensitive information

## Common Patterns
- Access token + Refresh token pattern
- Token introspection and validation middleware
- Secure authentication guards
- Password reset flows
- Account verification processes
- Role-based access control with JWT claims