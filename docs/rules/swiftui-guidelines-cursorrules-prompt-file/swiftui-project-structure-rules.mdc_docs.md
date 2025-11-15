# Documentation: swiftui-project-structure-rules.mdc

## File Metadata
- **Path**: `rules/swiftui-guidelines-cursorrules-prompt-file/swiftui-project-structure-rules.mdc`
- **Size**: 927 bytes (0.91 KB)
- **Lines**: 22
- **Words**: 112
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
10b1c050eed8a8ae11c4f4282872107059b82f1e4531e4e97e3a26f48fe199db
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 927
- **Line count**: 22
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/swiftui-guidelines-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

