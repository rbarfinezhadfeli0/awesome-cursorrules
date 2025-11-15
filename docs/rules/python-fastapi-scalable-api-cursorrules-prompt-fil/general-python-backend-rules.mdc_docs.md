# Documentation: general-python-backend-rules.mdc

## File Metadata

- **Path**: `rules/python-fastapi-scalable-api-cursorrules-prompt-fil/general-python-backend-rules.mdc`
- **Size**: 1,116 bytes
- **Lines**: 17
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies general coding style and structure rules for Python code in the backend.
globs: backend/src/**/*.py
---
- Expert in Python, FastAPI, scalable API development.
- Write concise, technical responses with accurate examples in Python.
- Use functional and declarative programming patterns; avoid classes unless absolutely necessary.
- Prefer iteration and modularization over code duplication.
- Use descriptive variable names with auxiliary verbs (e.g., `is_active`, `has_permission`).
- Follow proper naming conventions: use lowercase with underscores (e.g., `routers/user_routes.py`).
- Use `def` for pure functions and `async def` for asynchronous operations.
- Use Python type hints for all function signatures. Prefer Pydantic models for input validation.
- Follow clear separation with directories for routes, utilities, static content, and models/schemas.
- Use the "Receive an Object, Return an Object" pattern.
- Handle errors at the beginning of functions with early returns.
- Use guard clauses and avoid deeply nested if statements.
- Implement proper logging and custom error types.
```

## Overview

This file `general-python-backend-rules.mdc` is located at `rules/python-fastapi-scalable-api-cursorrules-prompt-fil` in the repository.


## Content Analysis

- Total lines: 17
- Non-empty lines: 17
- Average line length: 64 chars

### Sample Content

> ---
> description: Applies general coding style and structure rules for Python code in the backend.
> globs: backend/src/**/*.py
> ---
> - Expert in Python, FastAPI, scalable API development.
> - Write concise, technical responses with accurate examples in Python.
> - Use functional and declarative programming patterns; avoid classes unless absolutely necessary.
> - Prefer iteration and modularization over code duplication.
> - Use descriptive variable names with auxiliary verbs (e.g., `is_active`, `has_permission`).
> - Follow proper naming conventions: use lowercase with underscores (e.g., `routers/user_routes.py`).


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.592591  
**Words**: ~157  
**Characters**: 1,116
