# Documentation: nestjs-module-structure-guidelines.mdc

## File Metadata

- **Path**: `rules/typescript-nestjs-best-practices-cursorrules-promp/nestjs-module-structure-guidelines.mdc`
- **Size**: 506 bytes
- **Lines**: 12
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `nestjs-module-structure-guidelines.mdc` is located at `rules/typescript-nestjs-best-practices-cursorrules-promp` in the repository.


## Content Analysis

- Total lines: 12
- Non-empty lines: 12
- Average line length: 41 chars

### Sample Content

> ---
> description: Prescribes the structure and components within NestJS modules, including controllers, m
> globs: src/modules/**/*.*
> ---
> - One module per main domain/route.
> - One controller for its route.
> - And other controllers for secondary routes.
> - A models folder with data types.
> - DTOs validated with class-validator for inputs.
> - Declare simple types for outputs.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.306299  
**Words**: ~75  
**Characters**: 506
