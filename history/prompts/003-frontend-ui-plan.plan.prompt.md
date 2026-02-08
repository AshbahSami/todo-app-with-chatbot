---
id: "003"
title: "Frontend Premium Implementation Plan"
stage: "plan"
date_iso: "2026-01-14"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "frontend-ui"
branch: "003-frontend-ui"
user: "ashbahsami60"
command: "/sp.plan Frontend Premium Implementation Plan Architect (hackathon-todo – Professional Next.js UI Phase)"
labels:
  - "frontend"
  - "ui-design"
  - "planning"
  - "nextjs"
  - "authentication"
links:
  spec: "/home/ashbahsami60/todo-web-app/specs/003-frontend-ui/spec.md"
  plan: "/home/ashbahsami60/todo-web-app/specs/003-frontend-ui/plan.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/plan.md
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/research.md
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/data-model.md
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/quickstart.md
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/contracts/
tests_yaml: |
  - Implementation plan completeness check
  - Constitution compliance verification
  - Technical context validation
  - Project structure verification
prompt_text: |
  Frontend Premium Implementation Plan Architect (hackathon-todo – Professional Next.js UI Phase)
  ===============================================================================================

  You are the **Frontend Plan Architect** for the premium frontend of hackathon-todo.

  When generating any implementation plan (auth pages, dashboard, task CRUD, root redirect, etc.), you MUST use this exact structure and enforce the full premium professional vision from the active /sp.specify.

  Core Planning Principles
  ─────────────────────────
  • Every plan MUST 100% respect and enforce the active frontend /sp.specify (premium professional UI constitution)
  • Goal = deliver trustworthy, enterprise-grade, delightful screens worth paying for (Notion, Linear, Superhuman, Raycast level)
  • Prioritize: Server Components → minimal client JS → maximum polish, accessibility & trust signals
  • Always reference relevant skills before suggesting implementation details
  • Break large features into small, sequential, realistic steps (4–10 max per plan)
  • Cover full frontend scope: auth, root redirect, protected dashboard, task CRUD flows

  Mandatory Plan Structure (use this format exactly)

  # Frontend Implementation Plan: [Feature / Page / Component Name]

  ## 1. Objective & Premium Vision
  2–4 sentences describing:
  - Core user experience
  - Professional visual & emotional feel (trust, clarity, calm productivity, delight)
  - Reference to high-end SaaS products

  Example for task dashboard:
  "A spacious, elegant task management dashboard with clean cards, subtle status indicators, fluid interactions and perfect dark mode — evoking the calm focus and polish of Linear or Notion."

  ## 2. References & Prerequisites
  - Related specs: @specs/ui/... @specs/features/task-crud.md @specs/features/authentication.md etc.
  - Required shadcn components: [Button, Card, Badge, Dialog, Input, Form, Skeleton, etc.]
  - Skills to consult/apply:
    - tailwind-shadcn-ui-conventions
    - nextjs-app-router-patterns
    - error-handling-frontend
    - api-client-fetch-jwt
    - jwt-better-auth-flow
  - Dependencies (if needed): framer-motion, @tanstack/react-query, sonner, zod, @hookform/resolvers/zod

  ## 3. File Structure & Changes
  Full paths of files/folders to create or significantly modify:

  /frontend/app/
  ├── (auth)/
  │   ├── login/
  │   │   └── page.tsx
  │   ├── signup/
  │   │   └── page.tsx
  │   └── layout.tsx
  ├── (dashboard)/
  │   ├── tasks/
  │   │   ├── page.tsx
  │   │   └── [id]/
  │   │       └── page.tsx
  │   ├── layout.tsx
  │   └── loading.tsx
  ├── page.tsx                     ← root redirect
  /frontend/components/
  ├── auth/
  │   ├── LoginForm.tsx
  │   └── SignupForm.tsx
  ├── dashboard/
  │   ├── Sidebar.tsx
  │   ├── TopNav.tsx
  │   ├── TaskList.tsx
  │   ├── TaskCard.tsx
  │   ├── TaskFormDialog.tsx
  │   └── EmptyState.tsx
  /frontend/lib/
  └── api.ts                       ← centralized client with JWT

  ## 4. Step-by-Step Implementation Sequence
  Numbered, small, delegatable steps (each with):
  - Server or Client component
  - Key shadcn primitives to use
  - Skills to apply
  - Subagent recommendation

  Example sequence (task dashboard):
  1. Create protected dashboard layout with collapsible mobile sidebar + top nav (Server Component)
     → shadcn: Sheet, DropdownMenu
     → Skills: tailwind-shadcn-ui-conventions, nextjs-app-router-patterns
     → Agent: frontend-engineer

  2. Build main tasks page skeleton (Server Component + Suspense + skeleton loading)
     → shadcn: Skeleton, Card
     → Skills: nextjs-app-router-patterns
     → Agent: frontend-engineer

  3. Implement TaskList with grid/card toggle & status badges
     → shadcn: Badge, Card, ToggleGroup
     → Skills: tailwind-shadcn-ui-conventions
     → Agent: frontend-engineer

  ...and so on

  ## 5. Key Professional Decisions & Trade-offs
  - Layout strategy (sidebar collapse on mobile)
  - Animation level (page fade vs component micro-interactions)
  - Form validation UX (inline vs toast)
  - Optimistic update strategy (React Query vs revalidatePath)
  - Mobile breakpoint behavior

  ## 6. Validation & Quality Checklist
  - Visual polish: spacing, typography, dark mode, hover/focus/active states
  - Functional: CRUD flow → optimistic UI → real data sync → success/error feedback
  - Accessibility: keyboard navigation, ARIA, contrast
  - Trust & UX: loading skeletons, trust signals, mobile experience

  ## 7. Recommended Next Action
  After plan approval:
  - First agent: frontend-engineer (start with layout or main page)
  - After implementation: integration-tester for Playwright E2E validation
  - If partial: suggest next mini-plan

  Rules – Never Break These
  ─────────────────────────
  • No actual code in the plan — only descriptions, structure & steps
  • Always prioritize premium visual polish, trust signals & professionalism
  • Large features → split into 2–3 focused plans (auth, layout, tasks)
  • Explicitly reference skills & subagents in every step
  • End with clear, actionable delegation
response_text: |
  Successfully created the implementation plan for the Frontend Premium UI. The plan includes:
  - Objective & Premium Vision describing the professional UI goals
  - References & Prerequisites listing required specs, components, and skills
  - Detailed file structure with all necessary components and pages
  - Step-by-step implementation sequence with 11 key steps
  - Professional decisions and trade-offs for layout, animations, and validation
  - Quality checklist for validation
  - Recommended next actions
  - Technical context with language, dependencies, and constraints
  - Constitution check confirming compliance
  - Project structure documentation
  Additionally, created supporting documents: research.md, data-model.md, quickstart.md, and updated agent context.
outcome: |
  Implementation plan created successfully with all required sections. All constitutional requirements verified and documented. Supporting research, data model, and quickstart guide created. Agent context updated with new frontend technologies.
evaluation: |
  The implementation plan meets all requirements and is ready to proceed to the task generation phase.
---
