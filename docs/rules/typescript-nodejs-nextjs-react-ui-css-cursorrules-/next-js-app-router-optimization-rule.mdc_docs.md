# Documentation: next-js-app-router-optimization-rule.mdc

## File Metadata
- **Path**: `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-/next-js-app-router-optimization-rule.mdc`
- **Size**: 863 bytes (0.84 KB)
- **Lines**: 15
- **Words**: 121
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
8e81acf2f9009c1f3584d5d9c174f19064673b9c2ab59f18a20ec9acbab3ddb1
```

## Original Source

```mdc
---
description: Applies specifically to the Next.js App Router directory, focusing on performance optimization, minimizing client-side rendering, and following Next.js documentation for data fetching, rendering, and routing.
globs: app/**/*.{ts,tsx,js,jsx}
---
- Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components (RSC).
- Wrap client components in Suspense with fallback.
- Use dynamic loading for non-critical components.
- Optimize images: use WebP format, include size data, implement lazy loading.
- Use 'nuqs' for URL search parameter state management.
- Optimize Web Vitals (LCP, CLS, FID).
- Limit 'use client':
  - Favor server components and Next.js SSR.
  - Use only for Web API access in small components.
  - Avoid for data fetching or state management.
- Follow Next.js docs for Data Fetching, Rendering, and Routing.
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
- **Character count**: 863
- **Line count**: 15
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/typescript-nodejs-nextjs-react-ui-css-cursorrules-/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

