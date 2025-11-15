# Documentation: next-js-conventions.mdc

## File Metadata

- **Path**: `rules/nextjs-react-typescript-cursorrules-prompt-file/next-js-conventions.mdc`
- **Size**: 533 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Key Next.js conventions for state changes, web vitals, and client-side code usage.
globs: **/*.{ts,js,jsx,tsx}
---
- Rely on Next.js App Router for state changes.
- Prioritize Web Vitals (LCP, CLS, FID).
- Minimize 'use client' usage:
  - Prefer server components and Next.js SSR features.
  - Use 'use client' only for Web API access in small components.
  - Avoid using 'use client' for data fetching or state management.
  - Refer to Next.js documentation for Data Fetching, Rendering, and Routing best practices.
```

## Overview

This file `next-js-conventions.mdc` is located at `rules/nextjs-react-typescript-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 47 chars

### Sample Content

> ---
> description: Key Next.js conventions for state changes, web vitals, and client-side code usage.
> globs: **/*.{ts,js,jsx,tsx}
> ---
> - Rely on Next.js App Router for state changes.
> - Prioritize Web Vitals (LCP, CLS, FID).
> - Minimize 'use client' usage:
> - Prefer server components and Next.js SSR features.
> - Use 'use client' only for Web API access in small components.
> - Avoid using 'use client' for data fetching or state management.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.181143  
**Words**: ~82  
**Characters**: 533
