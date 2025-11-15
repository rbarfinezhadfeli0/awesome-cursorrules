# Documentation: error-handling-rules.mdc

## File Metadata

- **Path**: `rules/py-fast-api/error-handling-rules.mdc`
- **Size**: 833 bytes
- **Lines**: 14
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Guidelines for handling errors and edge cases in Python and FastAPI applications.
globs: **/*.py
---
- Prioritize error handling and edge cases:
  - Handle errors and edge cases at the beginning of functions.
  - Use early returns for error conditions to avoid deeply nested if statements.
  - Place the happy path last in the function for improved readability.
  - Avoid unnecessary else statements; use the if-return pattern instead.
  - Use guard clauses to handle preconditions and invalid states early.
  - Implement proper error logging and user-friendly error messages.
  - Use custom error types or error factories for consistent error handling.
- Use HTTPException for expected errors and model them as specific HTTP responses.
- Use middleware for handling unexpected errors, logging, and error monitoring.
```

## Overview

This file `error-handling-rules.mdc` is located at `rules/py-fast-api` in the repository.


## Content Analysis

- Total lines: 14
- Non-empty lines: 14
- Average line length: 58 chars

### Sample Content

> ---
> description: Guidelines for handling errors and edge cases in Python and FastAPI applications.
> globs: **/*.py
> ---
> - Prioritize error handling and edge cases:
> - Handle errors and edge cases at the beginning of functions.
> - Use early returns for error conditions to avoid deeply nested if statements.
> - Place the happy path last in the function for improved readability.
> - Avoid unnecessary else statements; use the if-return pattern instead.
> - Use guard clauses to handle preconditions and invalid states early.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.447861  
**Words**: ~126  
**Characters**: 833
