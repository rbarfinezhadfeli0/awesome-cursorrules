# Documentation: fastapi-startup-and-shutdown-events.mdc

## File Metadata

- **Path**: `rules/cursorrules-file-cursor-ai-python-fastapi-api/fastapi-startup-and-shutdown-events.mdc`
- **Size**: 280 bytes
- **Lines**: 5
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Recommends minimizing the use of startup and shutdown events in favor of lifespan context managers.
globs: **/main.py
---
- Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers for managing startup and shutdown events.
```

## Overview

This file `fastapi-startup-and-shutdown-events.mdc` is located at `rules/cursorrules-file-cursor-ai-python-fastapi-api` in the repository.


## Content Analysis

- Total lines: 5
- Non-empty lines: 5
- Average line length: 55 chars

### Sample Content

> ---
> description: Recommends minimizing the use of startup and shutdown events in favor of lifespan conte
> globs: **/main.py
> ---
> - Minimize @app.on_event("startup") and @app.on_event("shutdown"); prefer lifespan context managers 


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.684584  
**Words**: ~35  
**Characters**: 280
