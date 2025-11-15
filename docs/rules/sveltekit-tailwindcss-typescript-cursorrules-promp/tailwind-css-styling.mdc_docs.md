# Documentation: tailwind-css-styling.mdc

## File Metadata

- **Path**: `rules/sveltekit-tailwindcss-typescript-cursorrules-promp/tailwind-css-styling.mdc`
- **Size**: 576 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Enforces the use of Tailwind CSS for styling with dynamic classes in Svelte components. This provides a consistent and efficient way to style components using utility classes.
globs: **/*.svelte
---
- Styling
  - Use Tailwind CSS for styling
  - Utilize Tailwind's utility classes directly in the markup
  - For complex components, consider using Tailwind's @apply directive in a scoped <style> block
  - Use dynamic classes with template literals when necessary:
    svelte
    <div class={`bg-blue-500 p-4 ${isActive ? 'opacity-100' : 'opacity-50'}`}></div>
```

## Overview

This file `tailwind-css-styling.mdc` is located at `rules/sveltekit-tailwindcss-typescript-cursorrules-promp` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 51 chars

### Sample Content

> ---
> description: Enforces the use of Tailwind CSS for styling with dynamic classes in Svelte components.
> globs: **/*.svelte
> ---
> - Styling
> - Use Tailwind CSS for styling
> - Utilize Tailwind's utility classes directly in the markup
> - For complex components, consider using Tailwind's @apply directive in a scoped <style> block
> - Use dynamic classes with template literals when necessary:
> svelte


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.033024  
**Words**: ~81  
**Characters**: 576
