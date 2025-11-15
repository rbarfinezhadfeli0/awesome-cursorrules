# Documentation: error-handling-rules.mdc

## File Metadata

- **Path**: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/error-handling-rules.mdc`
- **Size**: 335 bytes
- **Lines**: 20
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for implementing error handling in Next.js 14 using error.tsx files.
globs: **/app/error.tsx
---
- For error handling (in error.tsx):
  tsx
  'use client'
  export default function Error({
    error,
    reset,
  }: {
    error: Error & { digest?: string }
    reset: () => void
  }) {
    return (



    );
  }
```

## Overview

This file `error-handling-rules.mdc` is located at `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup` in the repository.


## Content Analysis

- Total lines: 20
- Non-empty lines: 17
- Average line length: 15 chars

### Sample Content

> ---
> description: Rules for implementing error handling in Next.js 14 using error.tsx files.
> globs: **/app/error.tsx
> ---
> - For error handling (in error.tsx):
> tsx
> 'use client'
> export default function Error({
> error,
> reset,


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.642379  
**Words**: ~50  
**Characters**: 335
