# Documentation: performance-optimization-in-react-components.mdc

## File Metadata

- **Path**: `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil/performance-optimization-in-react-components.mdc`
- **Size**: 472 bytes
- **Lines**: 8
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies performance optimization techniques specifically to React components, focusing on minimizing client-side rendering and optimizing resource loading.
globs: components/**/*.tsx
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC)
- Wrap client components in Suspense with fallback
- Use dynamic loading for non-critical components
- Optimize images: use WebP format, include size data, implement lazy loading
```

## Overview

This file `performance-optimization-in-react-components.mdc` is located at `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil` in the repository.


## Content Analysis

- Total lines: 8
- Non-empty lines: 8
- Average line length: 58 chars

### Sample Content

> ---
> description: Applies performance optimization techniques specifically to React components, focusing 
> globs: components/**/*.tsx
> ---
> - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC)
> - Wrap client components in Suspense with fallback
> - Use dynamic loading for non-critical components
> - Optimize images: use WebP format, include size data, implement lazy loading


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.520567  
**Words**: ~61  
**Characters**: 472
