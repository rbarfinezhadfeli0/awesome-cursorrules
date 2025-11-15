# Documentation: next-js-app-router-optimization-rule.mdc

## File Metadata

- **Path**: `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-/next-js-app-router-optimization-rule.mdc`
- **Size**: 863 bytes
- **Lines**: 15
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies specifically to the Next.js App Router directory, focusing on performance optimization, minimizing client-side rendering, and following Next.js documentation for data fetching, rendering, and routing.
globs: app/**/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
- Use 'nuqs' for URL search parameter state management.
- Optimize Web Vitals (LCP, CLS, FID).
- Limit 'use client':
  - Favor server components and Next.js SSR.
  - Use only for Web API access in small components.
  - Avoid for data fetching or state management.
- Follow Next.js docs for Data Fetching, Rendering, and Routing.
```

## Overview

This file `next-js-app-router-optimization-rule.mdc` is located at `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-` in the repository.


## Content Analysis

- Total lines: 15
- Non-empty lines: 15
- Average line length: 56 chars

### Sample Content

> ---
> description: Applies specifically to the Next.js App Router directory, focusing on performance optim
> globs: app/**/*.{ts,tsx,js,jsx}
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use WebP format, include size data, implement lazy loading.
> - Use 'nuqs' for URL search parameter state management.
> - Optimize Web Vitals (LCP, CLS, FID).


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.451206  
**Words**: ~124  
**Characters**: 863
