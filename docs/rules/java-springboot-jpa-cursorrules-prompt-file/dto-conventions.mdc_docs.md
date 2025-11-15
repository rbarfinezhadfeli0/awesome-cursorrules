# Documentation: dto-conventions.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/dto-conventions.mdc`
- **Size**: 389 bytes
- **Lines**: 6
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Sets standards for Data Transfer Objects (DTOs), typically records, including parameter validation in compact canonical constructors.
globs: **/src/main/java/com/example/dtos/*.java
---
- Must be of type record, unless specified in a prompt otherwise.
- Must specify a compact canonical constructor to validate input parameter data (not null, blank, etc., as appropriate).
```

## Overview

This file `dto-conventions.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 6
- Non-empty lines: 6
- Average line length: 64 chars

### Sample Content

> ---
> description: Sets standards for Data Transfer Objects (DTOs), typically records, including parameter
> globs: **/src/main/java/com/example/dtos/*.java
> ---
> - Must be of type record, unless specified in a prompt otherwise.
> - Must specify a compact canonical constructor to validate input parameter data (not null, blank, et


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.928422  
**Words**: ~51  
**Characters**: 389
