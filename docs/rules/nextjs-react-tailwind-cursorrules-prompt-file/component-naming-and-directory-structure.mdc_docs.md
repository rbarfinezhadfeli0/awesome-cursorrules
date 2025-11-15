# Documentation: component-naming-and-directory-structure.mdc

## File Metadata
- **Path**: `rules/nextjs-react-tailwind-cursorrules-prompt-file/component-naming-and-directory-structure.mdc`
- **Size**: 841 bytes (0.82 KB)
- **Lines**: 22
- **Words**: 102
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
cf110cff488cba2e1033ae37411ac06779e26369d867d2f2084653c6c8bb7608
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 841
- **Line count**: 22
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-react-tailwind-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

