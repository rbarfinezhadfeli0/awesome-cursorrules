# Documentation: fastapi-application-structure.mdc

## File Metadata

- **Path**: `rules/python-fastapi-best-practices-cursorrules-prompt-f/fastapi-application-structure.mdc`
- **Size**: 695 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `fastapi-application-structure.mdc` is located at `rules/python-fastapi-best-practices-cursorrules-prompt-f` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 68 chars

### Sample Content

> ---
> description: Defines the preferred file structure and component usage for FastAPI applications.
> globs: **/main.py
> ---
> - File structure: exported router, sub-routes, utilities, static content, types (models, schemas).
> - Use functional components (plain functions) and Pydantic models for input validation and response 
> - Use declarative route definitions with clear return type annotations.
> - Use def for synchronous operations and async def for asynchronous ones.
> - Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers 
> - Use middleware for logging, error monitoring, and performance optimization.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.568855  
**Words**: ~90  
**Characters**: 695
