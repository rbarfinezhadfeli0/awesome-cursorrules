# Documentation: fastapi-application-rules.mdc

## File Metadata

- **Path**: `rules/py-fast-api/fastapi-application-rules.mdc`
- **Size**: 607 bytes
- **Lines**: 9
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specific guidelines for FastAPI application structure and setup in the main application file.
globs: **/main.py
---
- Use functional components (plain functions) and Pydantic models for input validation and response schemas.
- Use declarative route definitions with clear return type annotations.
- Use def for synchronous operations and async def for asynchronous ones.
- Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers for managing startup and shutdown events.
- Use middleware for logging, error monitoring, and performance optimization.
```

## Overview

This file `fastapi-application-rules.mdc` is located at `rules/py-fast-api` in the repository.


## Content Analysis

- Total lines: 9
- Non-empty lines: 9
- Average line length: 66 chars

### Sample Content

> ---
> description: Specific guidelines for FastAPI application structure and setup in the main application
> globs: **/main.py
> ---
> - Use functional components (plain functions) and Pydantic models for input validation and response 
> - Use declarative route definitions with clear return type annotations.
> - Use def for synchronous operations and async def for asynchronous ones.
> - Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers 
> - Use middleware for logging, error monitoring, and performance optimization.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.449053  
**Words**: ~80  
**Characters**: 607
