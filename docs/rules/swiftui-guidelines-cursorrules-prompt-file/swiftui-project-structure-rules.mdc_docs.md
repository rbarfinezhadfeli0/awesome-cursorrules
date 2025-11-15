# Documentation: swiftui-project-structure-rules.mdc

## File Metadata

- **Path**: `rules/swiftui-guidelines-cursorrules-prompt-file/swiftui-project-structure-rules.mdc`
- **Size**: 927 bytes
- **Lines**: 22
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Enforces a specific project structure for SwiftUI projects with main files, views, shared components, models, view models, services, utilities, resources and tests.
globs: Sources/**/*
---
- Enforce the following SwiftUI project structure:
  - The main folder contains a "Sources" folder with:
    - "App" for main files
    - "Views" divided into "Home" and "Profile" sections with their ViewModels
    - "Shared" for reusable components and modifiers
  - "Models" for data models
  - "ViewModels" for view-specific logic
  - "Services" with:
    - "Network" for networking
    - "Persistence" for data storage
  - "Utilities" for extensions, constants, and helpers
  - The "Resources" folder holds:
    - "Assets" for images and colors
    - "Localization" for localized strings
    - "Fonts" for custom fonts
  - The "Tests" folder includes:
    - "UnitTests" for unit testing
    - "UITests" for UI testing
```

## Overview

This file `swiftui-project-structure-rules.mdc` is located at `rules/swiftui-guidelines-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 22
- Non-empty lines: 22
- Average line length: 41 chars

### Sample Content

> ---
> description: Enforces a specific project structure for SwiftUI projects with main files, views, shar
> globs: Sources/**/*
> ---
> - Enforce the following SwiftUI project structure:
> - The main folder contains a "Sources" folder with:
> - "App" for main files
> - "Views" divided into "Home" and "Profile" sections with their ViewModels
> - "Shared" for reusable components and modifiers
> - "Models" for data models


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.092960  
**Words**: ~131  
**Characters**: 927
