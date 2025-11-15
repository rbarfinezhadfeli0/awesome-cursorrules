# Documentation: key-conventions-rule.mdc

## File Metadata
- **Path**: `rules/typescript-nextjs-cursorrules-prompt-file/key-conventions-rule.mdc`
- **Size**: 438 bytes (0.43 KB)
- **Lines**: 10
- **Words**: 65
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
688dbcb6ee4904d57a3d206d5986ddeacf96faec5181105fc2ff1c580c141a35
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 438
- **Line count**: 10
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/typescript-nextjs-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

