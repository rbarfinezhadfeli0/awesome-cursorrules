# Documentation: data-fetching-rules-for-server-components.mdc

## File Metadata

- **Path**: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/data-fetching-rules-for-server-components.mdc`
- **Size**: 486 bytes
- **Lines**: 15
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for data fetching in server components in Next.js 14.
globs: **/app/**/*.tsx
---
- For data fetching in server components (in .tsx files):
  tsx
  async function getData() {
    const res = await fetch('<https://api.example.com/data>', { next: { revalidate: 3600 } })
    if (!res.ok) throw new Error('Failed to fetch data')
    return res.json()
  }
  export default async function Page() {
    const data = await getData()
    // Render component using data
  }
```

## Overview

This file `data-fetching-rules-for-server-components.mdc` is located at `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup` in the repository.


## Content Analysis

- Total lines: 15
- Non-empty lines: 15
- Average line length: 31 chars

### Sample Content

> ---
> description: Rules for data fetching in server components in Next.js 14.
> globs: **/app/**/*.tsx
> ---
> - For data fetching in server components (in .tsx files):
> tsx
> async function getData() {
> const res = await fetch('<https://api.example.com/data>', { next: { revalidate: 3600 } })
> if (!res.ok) throw new Error('Failed to fetch data')
> return res.json()


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.641303  
**Words**: ~70  
**Characters**: 486
