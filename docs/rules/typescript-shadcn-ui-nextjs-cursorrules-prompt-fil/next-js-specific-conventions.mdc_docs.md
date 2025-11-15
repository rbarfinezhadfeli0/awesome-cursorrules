# Documentation: next-js-specific-conventions.mdc

## File Metadata

- **Path**: `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil/next-js-specific-conventions.mdc`
- **Size**: 467 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Enforces Next.js specific conventions for data fetching, rendering, and routing in the 'pages' directory.
globs: pages/**/*
---
- Use 'nuqs' for URL search parameter state management
- Optimize Web Vitals (LCP, CLS, FID)
- Limit 'use client':
  - Favor server components and Next.js SSR
  - Use only for Web API access in small components
  - Avoid for data fetching or state management
- Follow Next.js docs for Data Fetching, Rendering, and Routing
```

## Overview

This file `next-js-specific-conventions.mdc` is located at `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 41 chars

### Sample Content

> ---
> description: Enforces Next.js specific conventions for data fetching, rendering, and routing in the 
> globs: pages/**/*
> ---
> - Use 'nuqs' for URL search parameter state management
> - Optimize Web Vitals (LCP, CLS, FID)
> - Limit 'use client':
> - Favor server components and Next.js SSR
> - Use only for Web API access in small components
> - Avoid for data fetching or state management


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.518944  
**Words**: ~74  
**Characters**: 467
