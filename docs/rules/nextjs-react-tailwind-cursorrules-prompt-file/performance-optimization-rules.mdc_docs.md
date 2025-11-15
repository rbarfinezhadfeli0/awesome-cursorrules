# Documentation: performance-optimization-rules.mdc

## File Metadata
- **Path**: `rules/nextjs-react-tailwind-cursorrules-prompt-file/performance-optimization-rules.mdc`
- **Size**: 460 bytes (0.45 KB)
- **Lines**: 8
- **Words**: 60
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
3accc50c5aada44aa811b871bfcc7ea53aa13f920889e864efc556b7097deff3
```

## Original Source

```mdc
---
description: Rules for performance optimization in Next.js applications, including minimizing client-side logic, using Suspense, and optimizing images.
globs: **/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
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
- **Character count**: 460
- **Line count**: 8
- **Estimated reading time**: 0 minutes

### Content Description
This is a small file with minimal content.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-react-tailwind-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

