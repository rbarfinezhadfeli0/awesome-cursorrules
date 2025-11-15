# Documentation: data-fetching-rules-for-server-components.mdc

## File Metadata
- **Path**: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/data-fetching-rules-for-server-components.mdc`
- **Size**: 486 bytes (0.47 KB)
- **Lines**: 15
- **Words**: 66
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
bca59891e64a764b316da75a31bbb612066354565d1570566224932f00ca08e9
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 486
- **Line count**: 15
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

