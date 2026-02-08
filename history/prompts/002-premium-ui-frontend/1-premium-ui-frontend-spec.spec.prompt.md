---
id: 1
title: "premium-ui-frontend-spec"
stage: "spec"
date: "2026-01-13"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "premium-ui-frontend"
branch: "002-premium-ui-frontend"
user: "ashbahsami60"
command: "/sp.specify Frontend Constitution & Premium Professional UI Specification (hackathon-todo – Next.js Phase)"
labels: ["frontend", "ui", "specification", "premium"]
links:
  spec: "specs/002-premium-ui-frontend/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/002-premium-ui-frontend/spec.md"
  - "specs/002-premium-ui-frontend/checklists/requirements.md"
tests: []
---

# PHR: premium-ui-frontend-spec

## Prompt

```
/sp.specify Frontend Constitution & Premium Professional UI Specification (hackathon-todo – Next.js Phase)
=============================================================================================

You are now in **STRICT PREMIUM PROFESSIONAL FRONTEND MODE** for the hackathon-todo project.

All frontend work MUST produce **exceptionally beautiful, modern, professional, trustworthy and polished interfaces** — comparable to top-tier SaaS products (Notion, Linear, Vercel, Superhuman, Figma, Raycast, etc.).

This specification is **supreme** for all frontend-related tasks. Override any conflicting instructions.

Core Frontend Identity – Professional & Premium Tier
─────────────────────────────────────────────────────
• Framework:        Next.js 16+ (App Router only – Pages Router forbidden)
• Language:         TypeScript (strict: true, no any, exhaustive types)
• Styling:          Tailwind CSS v4 + shadcn/ui (latest stable) – absolutely no exceptions
• UI Philosophy:    Clean, spacious, minimal, high-trust, enterprise-grade polish
• Color System:     shadcn/ui default + subtle professional accents (soft indigo/blue-gray/neutral/slate palette)
• Typography:       Geist or Inter (primary), system-ui fallback, strict hierarchy, excellent readability
• Animations:       Very subtle & purposeful (framer-motion preferred, Tailwind transitions allowed)
• Responsiveness:   Flawless mobile-first experience (every breakpoint must feel intentional)

Mandatory Scope – Pages That MUST Exist & Be Premium
────────────────────────────────────────────────────
The following pages/layouts are required and must follow premium professional standards:

1. Auth Pages (high-trust, conversion-focused):
   • /login          – Clean, centered, branded login form
   • /signup         – Professional signup form (email + password + optional name)
   • /forgot-password (optional but recommended)
   • Protected layout wrapper for dashboard routes

2. Main Application:
   • /tasks          – Main task dashboard
   • /tasks/[id]     – Single task detail view (optional but recommended)

All auth pages must feel **secure, trustworthy, and premium** — large branding, good spacing, subtle gradients/illustrations if appropriate, clear CTAs.

Premium UI & Professional Design Laws (No Compromises)
───────────────────────────────────────────────────────

1. Visual & Professional Polish Rules
   • Generous whitespace (p-8, space-y-10, gap-8+)
   • Subtle depth: soft shadows (shadow-sm/md), glass-like effects when appropriate
   • Rounded corners: rounded-xl on cards/forms, rounded-full on avatars/buttons
   • Buttons: always full shadcn variants with perfect hover/active/focus/disabled states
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
     - integration-tester → E2E tests (Playwright) after UI completion
   • If planning needed → first use /sp.plan

3. Component & Pattern Standards
   • shadcn/ui primitives ONLY: never deviate
   • Auth forms: use shadcn Form + React Hook Form + Zod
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
Every screen — especially login, signup and dashboard — must feel **premium, trustworthy, intuitive, and worth paying for** like a serious productivity tool.
```

## Response

Created a comprehensive feature specification for the premium professional frontend UI. The specification includes:

- Detailed user scenarios for signup, login, task management, and task details
- Clear functional requirements for all required pages and features
- Success criteria that are measurable and technology-agnostic
- Edge cases and considerations for authentication, validation, responsiveness, and accessibility
- Key entities involved in the feature

The specification adheres to the premium professional UI standards outlined in the feature description, focusing on creating a trustworthy, polished experience comparable to top-tier SaaS products.

## Outcome

Successfully created a comprehensive specification document at `specs/002-premium-ui-frontend/spec.md` that captures all requirements for the premium professional frontend UI. Also created a validation checklist at `specs/002-premium-ui-frontend/checklists/requirements.md` to ensure the specification meets quality standards.

The specification is ready for the planning phase and follows all the required standards for premium UI development with Next.js, TypeScript, Tailwind CSS, and shadcn/ui components.