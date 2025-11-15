# Documentation: performance-optimization-rules.mdc

## File Metadata

- **Path**: `rules/typescript-nextjs-supabase-cursorrules-prompt-file/performance-optimization-rules.mdc`
- **Size**: 448 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for optimizing performance in Next.js applications, focusing on minimizing client-side code and optimizing images.
globs: /**/*.(ts|tsx)
---
- Minimize 'use client', 'useEffect', and 'useState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use Next.js Image component, include size data, implement lazy loading.
```

## Overview

This file `performance-optimization-rules.mdc` is located at `rules/typescript-nextjs-supabase-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 55 chars

### Sample Content

> ---
> description: Rules for optimizing performance in Next.js applications, focusing on minimizing client
> globs: /**/*.(ts|tsx)
> ---
> - Minimize 'use client', 'useEffect', and 'useState'; favor React Server Components (RSC).
> - Wrap client components in Suspense with fallback.
> - Use dynamic loading for non-critical components.
> - Optimize images: use Next.js Image component, include size data, implement lazy loading.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.375645  
**Words**: ~60  
**Characters**: 448
