# Documentation: component-naming-and-directory-structure.mdc

## File Metadata

- **Path**: `rules/nextjs-react-tailwind-cursorrules-prompt-file/component-naming-and-directory-structure.mdc`
- **Size**: 911 bytes
- **Lines**: 22
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for naming components and structuring directories within the src/components folder, including conventions for lowercase names with dashes.
globs: src/components/**/*
---
- All components should go in src/components and be named like new-component.tsx
- Use lowercase with dashes for directories (e.g., components/auth-wizard).
- Favor named exports for components.
- Within the /src/components folder, consider organizing components by type or feature:
  - By Type: Group components like forms, buttons, layout elements, etc.
  - By Feature: For larger applications, group components related to specific features or domains.
For example:
  /src/components
  ├── /ui
  │   ├── /Button
  │   ├── /Modal
  │   └── /Card
  ├── /forms
  │   ├── /TextField
  │   └── /Select
  └── /layout
      ├── /Navbar
      └── /Footer
```

## Overview

This file `component-naming-and-directory-structure.mdc` is located at `rules/nextjs-react-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 22
- Non-empty lines: 22
- Average line length: 37 chars

### Sample Content

> ---
> description: Rules for naming components and structuring directories within the src/components folde
> globs: src/components/**/*
> ---
> - All components should go in src/components and be named like new-component.tsx
> - Use lowercase with dashes for directories (e.g., components/auth-wizard).
> - Favor named exports for components.
> - Within the /src/components folder, consider organizing components by type or feature:
> - By Type: Group components like forms, buttons, layout elements, etc.
> - By Feature: For larger applications, group components related to specific features or domains.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.165990  
**Words**: ~115  
**Characters**: 841
