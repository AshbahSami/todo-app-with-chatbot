# Quickstart: Premium Professional Frontend UI

## Setup Instructions

1. **Prerequisites**
   - Node.js 18+
   - pnpm (recommended) or npm/yarn
   - Access to backend API with JWT authentication

2. **Installation**
   ```bash
   cd frontend
   pnpm install  # or npm install
   ```

3. **Environment Variables**
   ```env
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
   BETTER_AUTH_SECRET=your-secret-key
   ```

4. **Development Server**
   ```bash
   pnpm dev  # or npm run dev
   ```

## Available Pages
- `http://localhost:3000/signup` - Professional signup page
- `http://localhost:3000/login` - Secure login page
- `http://localhost:3000/tasks` - Premium task dashboard
- `http://localhost:3000/tasks/[id]` - Task detail view

## Key Components
- Authentication: JWT-based with Better Auth
- Forms: React Hook Form + Zod validation
- Notifications: sonner toast library
- UI Components: shadcn/ui primitives
- Styling: Tailwind CSS v4

## Building for Production
```bash
pnpm build
pnpm start
```