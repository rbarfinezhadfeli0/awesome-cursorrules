# Documentation: tailwind-css-best-practices.mdc

## File Metadata
- **Path**: `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file/tailwind-css-best-practices.mdc`
- **Size**: 1,541 bytes (1.50 KB)
- **Lines**: 22
- **Words**: 208
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
f2eba0b44b4a423099970cad6269e815b572fc38bff9ffcffbc6f8a7124e75ca
```

## Original Source

```mdc
---
description: Best practices for using Tailwind CSS in Next.js 15 and React 19 applications, including responsive design, custom configurations, and performance optimization.
globs: app/**/*
---
- Use Tailwind's utility-first approach for consistent styling.
- Leverage Tailwind's responsive prefixes (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`) for mobile-first responsive design.
- Use `@apply` directive sparingly; prefer utility classes directly in HTML/JSX.
- Create custom components with `@layer components` for repeated patterns.
- Use Tailwind's built-in design tokens for spacing, colors, and typography.
- Implement dark mode using Tailwind's `dark:` variant.
- Use `group` and `peer` variants for interactive states.
- Create custom utilities with `@layer utilities` for project-specific needs.
- Use `theme()` function to reference Tailwind's design tokens in custom CSS.
- Avoid arbitrary values (`w-[532px]`) when possible; define custom values in `tailwind.config.js`.
- Use `container` class for responsive containers with max-width constraints.
- Implement proper focus styles for accessibility using `focus:` and `focus-within:` variants.
- Use `sr-only` for screen reader-only content.
- Optimize for production by purging unused styles with `NODE_ENV=production`.
- Use plugins like `@tailwindcss/typography` for rich text content.
- Configure `content` paths properly in `tailwind.config.js` for purging.
- Extend themes rather than overriding default values when possible.
- Use `preflight` to reset browser default styles.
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
- **Character count**: 1,541
- **Line count**: 22
- **Estimated reading time**: 1 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

