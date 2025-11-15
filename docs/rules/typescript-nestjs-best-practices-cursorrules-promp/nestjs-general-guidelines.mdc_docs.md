# Documentation: nestjs-general-guidelines.mdc

## File Metadata

- **Path**: `rules/typescript-nestjs-best-practices-cursorrules-promp/nestjs-general-guidelines.mdc`
- **Size**: 1,052 bytes
- **Lines**: 26
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specifies NestJS-specific architectural principles, modular design, and testing practices within the 'src' directory.
globs: src/**/*.*
---
- Use modular architecture
- Encapsulate the API in modules.
  - One module per main domain/route.
  - One controller for its route.
  - And other controllers for secondary routes.
  - A models folder with data types.
  - DTOs validated with class-validator for inputs.
  - Declare simple types for outputs.
  - A services module with business logic and persistence.
  - One service per entity.
- A core module for nest artifacts
  - Global filters for exception handling.
  - Global middlewares for request management.
  - Guards for permission management.
  - Interceptors for request management.
- A shared module for services shared between modules.
  - Utilities
  - Shared business logic
- Use the standard Jest framework for testing.
- Write tests for each controller and service.
- Write end to end tests for each api module.
- Add a admin/test method to each controller as a smoke test.
```

## Overview

This file `nestjs-general-guidelines.mdc` is located at `rules/typescript-nestjs-best-practices-cursorrules-promp` in the repository.


## Content Analysis

- Total lines: 26
- Non-empty lines: 26
- Average line length: 39 chars

### Sample Content

> ---
> description: Specifies NestJS-specific architectural principles, modular design, and testing practic
> globs: src/**/*.*
> ---
> - Use modular architecture
> - Encapsulate the API in modules.
> - One module per main domain/route.
> - One controller for its route.
> - And other controllers for secondary routes.
> - A models folder with data types.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.304410  
**Words**: ~163  
**Characters**: 1,052
