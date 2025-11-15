# Documentation: fastapi-application-structure.mdc

## File Metadata
- **Path**: `rules/python-fastapi-best-practices-cursorrules-prompt-f/fastapi-application-structure.mdc`
- **Size**: 695 bytes (0.68 KB)
- **Lines**: 10
- **Words**: 88
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
30a3fac91a5a31ef931ec389bf46d80db96987161f4c14ab1b4e2b35437b8957
```

## Original Source

```mdc
---
description: Defines the preferred file structure and component usage for FastAPI applications.
globs: **/main.py
---
- File structure: exported router, sub-routes, utilities, static content, types (models, schemas).
- Use functional components (plain functions) and Pydantic models for input validation and response schemas.
- Use declarative route definitions with clear return type annotations.
- Use def for synchronous operations and async def for asynchronous ones.
- Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers for managing startup and shutdown events.
- Use middleware for logging, error monitoring, and performance optimization.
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
- **Character count**: 695
- **Line count**: 10
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/python-fastapi-best-practices-cursorrules-prompt-f/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

