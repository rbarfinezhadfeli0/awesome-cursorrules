# Documentation: general-code-guidelines.mdc

## File Metadata
- **Path**: `rules/sveltekit-tailwindcss-typescript-cursorrules-promp/general-code-guidelines.mdc`
- **Size**: 922 bytes (0.90 KB)
- **Lines**: 11
- **Words**: 129
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
bda24cc9c624798b05c8c56e31fd09419681bd11b7a0ad0a545c248572ed46e7
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 922
- **Line count**: 11
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/sveltekit-tailwindcss-typescript-cursorrules-promp/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

