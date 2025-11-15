# Documentation: next-js-conventions-and-best-practices.mdc

## File Metadata

- **Path**: `rules/nextjs-react-tailwind-cursorrules-prompt-file/next-js-conventions-and-best-practices.mdc`
- **Size**: 583 bytes
- **Lines**: 12
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for adhering to Next.js conventions, including data fetching, rendering, routing, and using 'nuqs' for URL search parameter state management.
globs: src/**/*
---
- Use 'nuqs' for URL search parameter state management.
- Optimize Web Vitals (LCP, CLS, FID).
- Limit 'use client':
  - Favor server components and Next.js SSR.
  - Use only for Web API access in small components.
  - Avoid for data fetching or state management.
- Follow Next.js docs for Data Fetching, Rendering, and Routing.
- Place both the /app and /components folders under a /src directory.
```

## Overview

This file `next-js-conventions-and-best-practices.mdc` is located at `rules/nextjs-react-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 12
- Non-empty lines: 12
- Average line length: 47 chars

### Sample Content

> ---
> description: Rules for adhering to Next.js conventions, including data fetching, rendering, routing,
> globs: src/**/*
> ---
> - Use 'nuqs' for URL search parameter state management.
> - Optimize Web Vitals (LCP, CLS, FID).
> - Limit 'use client':
> - Favor server components and Next.js SSR.
> - Use only for Web API access in small components.
> - Avoid for data fetching or state management.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.168394  
**Words**: ~92  
**Characters**: 583
