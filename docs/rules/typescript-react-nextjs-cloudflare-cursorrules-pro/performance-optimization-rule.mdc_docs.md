# Documentation: performance-optimization-rule.mdc

## File Metadata

- **Path**: `rules/typescript-react-nextjs-cloudflare-cursorrules-pro/performance-optimization-rule.mdc`
- **Size**: 435 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Focuses on performance optimization techniques, including minimizing client-side rendering and optimizing images.
globs: **/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
```

## Overview

This file `performance-optimization-rule.mdc` is located at `rules/typescript-react-nextjs-cloudflare-cursorrules-pro` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 53 chars

### Sample Content

> ---
> description: Focuses on performance optimization techniques, including minimizing client-side render
> globs: **/*.{ts,tsx,js,jsx}
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use WebP format, include size data, implement lazy loading.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.490134  
**Words**: ~56  
**Characters**: 435
