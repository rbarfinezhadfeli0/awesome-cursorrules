# Documentation: next-js-conventions.mdc

## File Metadata
- **Path**: `rules/nextjs-react-typescript-cursorrules-prompt-file/next-js-conventions.mdc`
- **Size**: 533 bytes (0.52 KB)
- **Lines**: 11
- **Words**: 81
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
5c6b9f2bf055c98a10fee3d37a2e23195861b80370ee33db0f8ba0f950868cf3
```

## Original Source

```mdc
---
description: Key Next.js conventions for state changes, web vitals, and client-side code usage.
globs: **/*.{ts,js,jsx,tsx}
---
- Rely on Next.js App Router for state changes.
- Prioritize Web Vitals (LCP, CLS, FID).
- Minimize 'use client' usage:
  - Prefer server components and Next.js SSR features.
  - Use 'use client' only for Web API access in small components.
  - Avoid using 'use client' for data fetching or state management.
  - Refer to Next.js documentation for Data Fetching, Rendering, and Routing best practices.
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
- **Character count**: 533
- **Line count**: 11
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-react-typescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

