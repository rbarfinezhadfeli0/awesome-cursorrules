# Documentation: fastapi-performance-optimization.mdc

## File Metadata

- **Path**: `rules/python-fastapi-best-practices-cursorrules-prompt-f/fastapi-performance-optimization.mdc`
- **Size**: 691 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Optimizes performance in FastAPI APIs by using async functions, caching, and other techniques.
globs: **/api/**/*.py
---
- Optimize for performance using async functions for I/O-bound tasks, caching strategies, and lazy loading.
- Use HTTPException for expected errors and model them as specific HTTP responses.
- Minimize blocking I/O operations; use asynchronous operations for all database calls and external API requests.
- Implement caching for static and frequently accessed data using tools like Redis or in-memory stores.
- Optimize data serialization and deserialization with Pydantic.
- Use lazy loading techniques for large datasets and substantial API responses.
```

## Overview

This file `fastapi-performance-optimization.mdc` is located at `rules/python-fastapi-best-practices-cursorrules-prompt-f` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 68 chars

### Sample Content

> ---
> description: Optimizes performance in FastAPI APIs by using async functions, caching, and other tech
> globs: **/api/**/*.py
> ---
> - Optimize for performance using async functions for I/O-bound tasks, caching strategies, and lazy l
> - Use HTTPException for expected errors and model them as specific HTTP responses.
> - Minimize blocking I/O operations; use asynchronous operations for all database calls and external 
> - Implement caching for static and frequently accessed data using tools like Redis or in-memory stor
> - Optimize data serialization and deserialization with Pydantic.
> - Use lazy loading techniques for large datasets and substantial API responses.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.574258  
**Words**: ~98  
**Characters**: 691
