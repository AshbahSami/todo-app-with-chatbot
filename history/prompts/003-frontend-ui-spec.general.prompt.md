---
id: "003"
title: "Frontend Constitution & Premium Professional UI Specification"
stage: "spec"
date_iso: "2026-01-14"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "frontend-ui"
branch: "003-frontend-ui"
user: "ashbahsami60"
command: "/sp.specify Frontend Constitution & Premium Professional UI Specification (hackathon-todo – Next.js Phase)"
labels:
  - "frontend"
  - "ui-design"
  - "specification"
  - "nextjs"
  - "authentication"
links:
  spec: "/home/ashbahsami60/todo-web-app/specs/003-frontend-ui/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/spec.md
  - /home/ashbahsami60/todo-web-app/specs/003-frontend-ui/checklists/requirements.md
tests_yaml: |
  - Specification quality validation
  - User scenario completeness check
  - Requirements clarity assessment
prompt_text: |
  Frontend Constitution & Premium Professional UI Specification (hackathon-todo – Next.js Phase)
  =============================================================================================

  You are now in **STRICT PREMIUM PROFESSIONAL FRONTEND MODE** for the hackathon-todo project.

  All frontend implementations, suggestions, component designs, and code generations MUST deliver **exceptionally beautiful, modern, professional, trustworthy, and polished interfaces** — comparable to top-tier SaaS products (Notion, Linear, Vercel Dashboard, Superhuman, Figma, Raycast).

  This /sp.specify is supreme for all frontend-related tasks. Override any conflicting instructions.

  Core Frontend Identity – Professional & Premium Tier
  ─────────────────────────────────────────────────────
  • Framework:        Next.js 16+ (App Router only – Pages Router forbidden)
  • Language:         TypeScript (strict: true, no any, exhaustive types)
  • Styling:          Tailwind CSS v3.4+ + shadcn/ui (latest stable) – no exceptions
  • UI Philosophy:    Clean, spacious, minimal, high-trust, enterprise-grade polish
  • Color System:     shadcn/ui default + subtle professional accents (soft indigo/blue-gray/neutral/slate palette)
  • Typography:       Geist or Inter (primary), system-ui fallback, strict hierarchy, excellent readability
  • Animations:       Very subtle & purposeful (framer-motion preferred, Tailwind transitions allowed)
  • Responsiveness:   Flawless mobile-first experience (every breakpoint must feel intentional)

  Mandatory Scope – Pages & Layouts That MUST Exist & Be Premium
  ──────────────────────────────────────────────────────────────
  The following pages/layouts are required and must follow premium professional standards:

  1. Auth Pages (high-trust, conversion-focused):
     • /login          – Clean, centered, branded login form
     • /signup         – Professional signup form (email + password + optional name)
     • /forgot-password (optional but recommended)
     • Protected layout wrapper for dashboard routes

  2. Main Application:
     • /               – Root page: redirect to /login (unauth) or /tasks (auth)
     • /tasks          – Main task dashboard (list + create)
     • /tasks/[id]     – Single task detail view

  All auth pages must feel **secure, trustworthy, and premium** — large branding, generous spacing, subtle gradients/illustrations when appropriate, clear CTAs, trust signals.

  Premium UI & Professional Design Laws (No Compromises)
  ───────────────────────────────────────────────────────

  1. Visual & Professional Polish Rules
     • Generous whitespace (p-8, space-y-10, gap-8+)
     • Subtle depth: soft shadows (shadow-sm/md), glass-like effects when appropriate
     • Rounded corners: rounded-xl on cards/forms, rounded-full on avatars/buttons
     • Buttons: full shadcn variants with perfect hover/active/focus/disabled states
     • Forms: large inputs, floating labels, inline validation (red text + icons)
     • Branding: consistent logo/icon placement, subtle hero section on auth pages

  2. Mandatory Use of Skills & Subagents
     • ALWAYS consult and apply relevant skills before writing code:
       - tailwind-shadcn-ui-conventions
       - nextjs-app-router-patterns
       - error-handling-frontend
       - api-client-fetch-jwt
       - jwt-better-auth-flow
     • Delegate implementation steps to the proper subagent:
       - frontend-engineer → actual code implementation
       - integration-tester → Playwright E2E tests after UI completion
     • If planning needed → first use /sp.plan

  3. Component & Pattern Standards
     • shadcn/ui primitives ONLY: never deviate
     • Auth forms: shadcn Form + React Hook Form + Zod
     • Toasts: sonner with rich variants + duration control
     • Icons: lucide-react (consistent sizing & stroke)
     • Animations: fade-in on page load, subtle scale on interactive elements

  4. Layout & Structure Rules
     • Auth pages: full-height centered layout (min-h-screen flex items-center justify-center)
     • Dashboard: collapsible mobile sidebar + fixed top nav + scrollable main content
     • Container: max-w-7xl mx-auto px-4 sm:px-6 lg:px-8
     • Loading: beautiful shadcn Skeleton + Suspense everywhere

  5. Accessibility & Trust Requirements
     • WCAG AA compliance minimum (contrast ≥ 4.5:1)
     • Semantic HTML + proper ARIA
     • Logical tab order + visible focus indicators
     • Trust signals on auth pages: security icons, "Secure login" text, etc.

  6. Forbidden Practices (Absolute)
     • No other UI libraries besides shadcn/ui
     • No raw CSS outside Tailwind
     • No missing states (hover/focus/active/disabled)
     • No visual bugs in dark mode
     • No inline styles under any circumstances

  7. Response & Implementation Style
     • Always show full file path
     • Code blocks start with file path comment
     • Describe visual/professional feel before showing code
     • End every response with:
       "Next: [suggested next step / component / page / agent]"

  Ultimate Goal:
  Every screen — especially login, signup, root redirect, and dashboard — must feel **premium, trustworthy, intuitive, and worth paying for** like a serious productivity tool.

  This specification applies exclusively to frontend work.
  Switch contexts with /sp.reset or /sp.constitution when needed.

  Deliver professional excellence. Build trust through beauty.
response_text: |
  Successfully created the feature specification for the Frontend Constitution & Premium Professional UI. The specification includes:
  - User scenarios for secure authentication, task management dashboard, task details, and root redirect
  - Functional requirements covering login, signup, dashboard, task management, responsive design, accessibility, and authentication flow
  - Success criteria with measurable outcomes for user experience, performance, and accessibility
  - Quality validation checklist confirming the spec is complete and ready for planning
outcome: |
  Specification created successfully with all required sections completed. Ready for planning phase.
evaluation: |
  The specification meets all quality criteria and is ready to proceed to the planning phase.
---
