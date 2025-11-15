# Documentation: nativescript---project-structure.mdc

## File Metadata
- **Path**: `rules/nativescript-cursorrules-prompt-file/nativescript---project-structure.mdc`
- **Size**: 621 bytes (0.61 KB)
- **Lines**: 17
- **Words**: 80
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
c9e8c26268f806fd7d5581bbd060aad18f68debca705b6ef464297080abd9f87
```

## Original Source

```mdc
---
description: Enforces the recommended folder structure for NativeScript projects at the root level, including assets, src, and nativescript.config.ts.
globs: *.*
---
- Ensure the following structure is present at the root of your NativeScript project with the exception of some frameworks which may use `app/` instead of `src/`. The other exception is that in web based editors like StackBlitz or Bolt, the `App_Resources` can be omitted:
  - App_Resources/
    - Android/
    - iOS/
  - src/
    - assets/
    - components/
    - fonts/
    - services/
    - utils/
  - nativescript.config.ts
  - tailwind.config.js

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
- **Character count**: 621
- **Line count**: 17
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nativescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

