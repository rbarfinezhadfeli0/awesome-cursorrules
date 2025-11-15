# Documentation: fastapi-backend-conventions.mdc

## File Metadata

- **Path**: `rules/python-fastapi-scalable-api-cursorrules-prompt-fil/fastapi-backend-conventions.mdc`
- **Size**: 437 bytes
- **Lines**: 9
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Defines conventions specific to FastAPI usage in the backend.
globs: backend/src/**/*.py
---
- Follow RESTful API design principles.
- Rely on FastAPI’s dependency injection system for managing state and shared resources.
- Use SQLAlchemy 2.0 for ORM features, if applicable.
- Ensure CORS is properly configured for local development.
- No authentication or authorization is required for users to access the platform.
```

## Overview

This file `fastapi-backend-conventions.mdc` is located at `rules/python-fastapi-scalable-api-cursorrules-prompt-fil` in the repository.


## Content Analysis

- Total lines: 9
- Non-empty lines: 9
- Average line length: 47 chars

### Sample Content

> ---
> description: Defines conventions specific to FastAPI usage in the backend.
> globs: backend/src/**/*.py
> ---
> - Follow RESTful API design principles.
> - Rely on FastAPI’s dependency injection system for managing state and shared resources.
> - Use SQLAlchemy 2.0 for ORM features, if applicable.
> - Ensure CORS is properly configured for local development.
> - No authentication or authorization is required for users to access the platform.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.590146  
**Words**: ~64  
**Characters**: 435
