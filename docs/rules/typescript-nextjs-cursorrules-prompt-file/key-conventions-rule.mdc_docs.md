# Documentation: key-conventions-rule.mdc

## File Metadata

- **Path**: `rules/typescript-nextjs-cursorrules-prompt-file/key-conventions-rule.mdc`
- **Size**: 438 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Key Conventions for Next.js projects like usage of 'nuqs', web vitals optimization, and limitation of client-side components.
globs: **/*.{ts,tsx,js,jsx}
---
- Use 'nuqs' for URL search parameter state management.
- Optimize Web Vitals (LCP, CLS, FID).
- Limit 'use client':
  - Favor server components and Next.js SSR.
  - Use only for Web API access in small components.
  - Avoid for data fetching or state management.
```

## Overview

This file `key-conventions-rule.mdc` is located at `rules/typescript-nextjs-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 42 chars

### Sample Content

> ---
> description: Key Conventions for Next.js projects like usage of 'nuqs', web vitals optimization, and
> globs: **/*.{ts,tsx,js,jsx}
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

**Generated**: 2025-11-15T08:55:04.322857  
**Words**: ~67  
**Characters**: 438
