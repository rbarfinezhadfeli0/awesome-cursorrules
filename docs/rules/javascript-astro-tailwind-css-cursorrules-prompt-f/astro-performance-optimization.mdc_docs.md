# Documentation: astro-performance-optimization.mdc

## File Metadata
- **Path**: `rules/javascript-astro-tailwind-css-cursorrules-prompt-f/astro-performance-optimization.mdc`
- **Size**: 589 bytes (0.58 KB)
- **Lines**: 13
- **Words**: 74
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
64ed9fd43233f98f6102648268a9cd0e26e172d861fa206fd4cb71ac522c6903
```

## Original Source

```mdc
---
description: Rules for performance optimization in Astro, emphasizing static generation and partial hydration.
globs: src/**/*.*
---
Performance Optimization

- Minimize use of client-side JavaScript; leverage Astro's static generation.
- Use the client:* directives judiciously for partial hydration:
  - client:load for immediately needed interactivity
  - client:idle for non-critical interactivity
  - client:visible for components that should hydrate when visible
- Implement proper lazy loading for images and other assets.
- Utilize Astro's built-in asset optimization features.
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
- **Character count**: 589
- **Line count**: 13
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/javascript-astro-tailwind-css-cursorrules-prompt-f/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

