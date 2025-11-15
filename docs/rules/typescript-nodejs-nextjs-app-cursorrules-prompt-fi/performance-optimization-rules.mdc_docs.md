# Documentation: performance-optimization-rules.mdc

## File Metadata

- **Path**: `rules/typescript-nodejs-nextjs-app-cursorrules-prompt-fi/performance-optimization-rules.mdc`
- **Size**: 387 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules focused on performance optimization within the Next.js app directory.
globs: app/**/*.*
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
```

## Overview

This file `performance-optimization-rules.mdc` is located at `rules/typescript-nodejs-nextjs-app-cursorrules-prompt-fi` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 47 chars

### Sample Content

> ---
> description: Rules focused on performance optimization within the Next.js app directory.
> globs: app/**/*.*
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use WebP format, include size data, implement lazy loading.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.425800  
**Words**: ~54  
**Characters**: 387
