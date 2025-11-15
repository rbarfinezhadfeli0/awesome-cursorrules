# Documentation: nestjs-module-structure-guidelines.mdc

## File Metadata
- **Path**: `rules/typescript-nestjs-best-practices-cursorrules-promp/nestjs-module-structure-guidelines.mdc`
- **Size**: 506 bytes (0.49 KB)
- **Lines**: 12
- **Words**: 68
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
f9e32b6ca175fcd0c0c455c5d8b39114fab65bd5f74321d634867f7f41915024
```

## Original Source

```mdc
---
description: Prescribes the structure and components within NestJS modules, including controllers, models, DTOs, and services, ensuring API encapsulation.
globs: src/modules/**/*.*
---
- One module per main domain/route.
- One controller for its route.
- And other controllers for secondary routes.
- A models folder with data types.
- DTOs validated with class-validator for inputs.
- Declare simple types for outputs.
- A services module with business logic and persistence.
- One service per entity.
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
- **Character count**: 506
- **Line count**: 12
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/typescript-nestjs-best-practices-cursorrules-promp/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

