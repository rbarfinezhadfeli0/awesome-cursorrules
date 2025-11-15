# Documentation: performance-optimization-rules.mdc

## File Metadata

- **Path**: `rules/nextjs-react-tailwind-cursorrules-prompt-file/performance-optimization-rules.mdc`
- **Size**: 460 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for performance optimization in Next.js applications, including minimizing client-side logic, using Suspense, and optimizing images.
globs: **/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
```

## Overview

This file `performance-optimization-rules.mdc` is located at `rules/nextjs-react-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 56 chars

### Sample Content

> ---
> description: Rules for performance optimization in Next.js applications, including minimizing client
> globs: **/*.{ts,tsx,js,jsx}
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use WebP format, include size data, implement lazy loading.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.169481  
**Words**: ~60  
**Characters**: 460
