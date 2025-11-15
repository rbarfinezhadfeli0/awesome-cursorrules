# Documentation: next-js-specific-conventions.mdc

## File Metadata
- **Path**: `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil/next-js-specific-conventions.mdc`
- **Size**: 467 bytes (0.46 KB)
- **Lines**: 11
- **Words**: 68
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
840579ebf1551aa93859e87d84b5bf95744e9431cec3b2bfc4b57ac3befbf56c
```

## Original Source

```mdc
---
description: Enforces Next.js specific conventions for data fetching, rendering, and routing in the 'pages' directory.
globs: pages/**/*
---
- Use 'nuqs' for URL search parameter state management
- Optimize Web Vitals (LCP, CLS, FID)
- Limit 'use client':
  - Favor server components and Next.js SSR
  - Use only for Web API access in small components
  - Avoid for data fetching or state management
- Follow Next.js docs for Data Fetching, Rendering, and Routing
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
- **Character count**: 467
- **Line count**: 11
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/typescript-shadcn-ui-nextjs-cursorrules-prompt-fil/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

