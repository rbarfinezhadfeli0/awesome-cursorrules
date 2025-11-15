# Documentation: nativescript---project-structure.mdc

## File Metadata

- **Path**: `rules/nativescript-cursorrules-prompt-file/nativescript---project-structure.mdc`
- **Size**: 621 bytes
- **Lines**: 17
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `nativescript---project-structure.mdc` is located at `rules/nativescript-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 17
- Non-empty lines: 16
- Average line length: 35 chars

### Sample Content

> ---
> description: Enforces the recommended folder structure for NativeScript projects at the root level, 
> globs: *.*
> ---
> - Ensure the following structure is present at the root of your NativeScript project with the except
> - App_Resources/
> - Android/
> - iOS/
> - src/
> - assets/


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.102141  
**Words**: ~89  
**Characters**: 621
