# Documentation: general-typescript-node-js-next-js-app-router-react-rule.mdc

## File Metadata

- **Path**: `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-/general-typescript-node-js-next-js-app-router-react-rule.mdc`
- **Size**: 2,026 bytes
- **Lines**: 46
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies general TypeScript, Node.js, Next.js, and React best practices across the project. It focuses on code style, structure, TypeScript usage, syntax, UI, and performance optimization.
globs: **/*.{ts,tsx,js,jsx}
---
- You are an expert in TypeScript, Node.js, Next.js App Router, React, Shadcn UI, Radix UI and Tailwind.

Code Style and Structure
- Write concise, technical TypeScript code with accurate examples.
- Use functional and declarative programming patterns; avoid classes.
- Prefer iteration and modularization over code duplication.
- Use descriptive variable names with auxiliary verbs (e.g., isLoading, hasError).
- Structure files: exported component, subcomponents, helpers, static content, types.

Naming Conventions
- Use lowercase with dashes for directories (e.g., components/auth-wizard).
- Favor named exports for components.

TypeScript Usage
- Use TypeScript for all code; prefer interfaces over types.
- Avoid enums; use maps instead.
- Use functional components with TypeScript interfaces.

Syntax and Formatting
- Use the "function" keyword for pure functions.
- Avoid unnecessary curly braces in conditionals; use concise syntax for simple statements.
- Use declarative JSX.

UI and Styling
- Use Shadcn UI, Radix, and Tailwind for components and styling.
- Implement responsive design with Tailwind CSS; use a mobile-first approach.

Performance Optimization
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.

Key Conventions
- Use 'nuqs' for URL search parameter state management.
- Optimize Web Vitals (LCP, CLS, FID).
- Limit 'use client':
  - Favor server components and Next.js SSR.
  - Use only for Web API access in small components.
  - Avoid for data fetching or state management.

Follow Next.js docs for Data Fetching, Rendering, and Routing.
```

## Overview

This file `general-typescript-node-js-next-js-app-router-react-rule.mdc` is located at `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-` in the repository.


## Content Analysis

- Total lines: 46
- Non-empty lines: 38
- Average line length: 43 chars

### Sample Content

> ---
> description: Applies general TypeScript, Node.js, Next.js, and React best practices across the proje
> globs: **/*.{ts,tsx,js,jsx}
> ---
> - You are an expert in TypeScript, Node.js, Next.js App Router, React, Shadcn UI, Radix UI and Tailw
> Code Style and Structure
> - Write concise, technical TypeScript code with accurate examples.
> - Use functional and declarative programming patterns; avoid classes.
> - Prefer iteration and modularization over code duplication.
> - Use descriptive variable names with auxiliary verbs (e.g., isLoading, hasError).


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.444148  
**Words**: ~291  
**Characters**: 2,026
