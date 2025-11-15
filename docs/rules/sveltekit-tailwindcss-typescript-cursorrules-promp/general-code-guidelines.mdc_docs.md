# Documentation: general-code-guidelines.mdc

## File Metadata

- **Path**: `rules/sveltekit-tailwindcss-typescript-cursorrules-promp/general-code-guidelines.mdc`
- **Size**: 922 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Outlines the general code guidelines to be followed, including early returns, Tailwind CSS for styling, and descriptive naming conventions. This ensures consistency and readability across the codebase.
globs: **/*.{svelte,js,ts,jsx,tsx,html,css}
---
- Adhere to the following guidelines in your code:
  - Utilize early returns for code readability.
  - Use Tailwind classes for styling HTML elements instead of CSS or <style> tags.
  - Prefer "class:" instead of the tertiary operator in class tags when possible.
  - Employ descriptive variable and function/const names, and prefix event functions with "handle," such as "handleClick" for onClick and "handleKeyDown" for onKeyDown.
  - Implement accessibility features on elements, including tabindex="0", aria-label, on:click, on:keydown, and similar attributes for tags like <button>.
  - Use consts instead of functions, and define a type if possible.
```

## Overview

This file `general-code-guidelines.mdc` is located at `rules/sveltekit-tailwindcss-typescript-cursorrules-promp` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 82 chars

### Sample Content

> ---
> description: Outlines the general code guidelines to be followed, including early returns, Tailwind 
> globs: **/*.{svelte,js,ts,jsx,tsx,html,css}
> ---
> - Adhere to the following guidelines in your code:
> - Utilize early returns for code readability.
> - Use Tailwind classes for styling HTML elements instead of CSS or <style> tags.
> - Prefer "class:" instead of the tertiary operator in class tags when possible.
> - Employ descriptive variable and function/const names, and prefix event functions with "handle," su
> - Implement accessibility features on elements, including tabindex="0", aria-label, on:click, on:key


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.020632  
**Words**: ~127  
**Characters**: 922
