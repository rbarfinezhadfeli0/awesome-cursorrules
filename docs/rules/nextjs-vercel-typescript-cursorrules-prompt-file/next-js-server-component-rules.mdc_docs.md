# Documentation: next-js-server-component-rules.mdc

## File Metadata

- **Path**: `rules/nextjs-vercel-typescript-cursorrules-prompt-file/next-js-server-component-rules.mdc`
- **Size**: 488 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Defines rules specifically for Next.js React Server Components (RSC) within the 'app' directory.
globs: app/**/*.tsx
---
- Minimize `use client`, `useEffect`, and `setState`; favor React Server Components (RSC).
- Wrap client components in `Suspense` with fallback.
- Follow Next.js docs for Data Fetching, Rendering, and Routing.
- Favor server components and Next.js SSR.
- Use only for Web API access in small components.
- Avoid for data fetching or state management.
```

## Overview

This file `next-js-server-component-rules.mdc` is located at `rules/nextjs-vercel-typescript-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 47 chars

### Sample Content

> ---
> description: Defines rules specifically for Next.js React Server Components (RSC) within the 'app' d
> globs: app/**/*.tsx
> ---
> - Minimize `use client`, `useEffect`, and `setState`; favor React Server Components (RSC).
> - Wrap client components in `Suspense` with fallback.
> - Follow Next.js docs for Data Fetching, Rendering, and Routing.
> - Favor server components and Next.js SSR.
> - Use only for Web API access in small components.
> - Avoid for data fetching or state management.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.279027  
**Words**: ~73  
**Characters**: 488
