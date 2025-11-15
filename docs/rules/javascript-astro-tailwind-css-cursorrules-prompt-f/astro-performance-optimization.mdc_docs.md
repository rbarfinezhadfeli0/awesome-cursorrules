# Documentation: astro-performance-optimization.mdc

## File Metadata

- **Path**: `rules/javascript-astro-tailwind-css-cursorrules-prompt-f/astro-performance-optimization.mdc`
- **Size**: 589 bytes
- **Lines**: 13
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `astro-performance-optimization.mdc` is located at `rules/javascript-astro-tailwind-css-cursorrules-prompt-f` in the repository.


## Content Analysis

- Total lines: 13
- Non-empty lines: 12
- Average line length: 44 chars

### Sample Content

> ---
> description: Rules for performance optimization in Astro, emphasizing static generation and partial 
> globs: src/**/*.*
> ---
> Performance Optimization
> - Minimize use of client-side JavaScript; leverage Astro's static generation.
> - Use the client:* directives judiciously for partial hydration:
> - client:load for immediately needed interactivity
> - client:idle for non-critical interactivity
> - client:visible for components that should hydrate when visible


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.948987  
**Words**: ~75  
**Characters**: 589
