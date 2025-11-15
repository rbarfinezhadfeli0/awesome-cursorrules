# Documentation: next-js-15-async-request-api-rules.mdc

## File Metadata

- **Path**: `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file/next-js-15-async-request-api-rules.mdc`
- **Size**: 462 bytes
- **Lines**: 14
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Dictates how asynchronous requests should be handled within Next.js 15, specifically concerning runtime APIs.
globs: app/**/*
---
- Always use async versions of runtime APIs:
  typescript
  const cookieStore = await cookies()
  const headersList = await headers()
  const { isEnabled } = await draftMode()
  
- Handle async params in layouts/pages:
  typescript
  const params = await props.params
  const searchParams = await props.searchParams
```

## Overview

This file `next-js-15-async-request-api-rules.mdc` is located at `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 14
- Non-empty lines: 13
- Average line length: 32 chars

### Sample Content

> ---
> description: Dictates how asynchronous requests should be handled within Next.js 15, specifically co
> globs: app/**/*
> ---
> - Always use async versions of runtime APIs:
> typescript
> const cookieStore = await cookies()
> const headersList = await headers()
> const { isEnabled } = await draftMode()
> - Handle async params in layouts/pages:


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.292637  
**Words**: ~62  
**Characters**: 462
