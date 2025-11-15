# Documentation: performance-optimization-rule.mdc

## File Metadata

- **Path**: `rules/typescript-nextjs-cursorrules-prompt-file/performance-optimization-rule.mdc`
- **Size**: 418 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for performance optimization, including minimizing client-side code and optimizing images.
globs: **/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
```

## Overview

This file `performance-optimization-rule.mdc` is located at `rules/typescript-nextjs-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 51 chars

### Sample Content

> ---
> description: Rules for performance optimization, including minimizing client-side code and optimizin
> globs: **/*.{ts,tsx,js,jsx}
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use WebP format, include size data, implement lazy loading.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.327829  
**Words**: ~55  
**Characters**: 418
