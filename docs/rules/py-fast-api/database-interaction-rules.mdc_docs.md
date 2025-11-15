# Documentation: database-interaction-rules.mdc

## File Metadata

- **Path**: `rules/py-fast-api/database-interaction-rules.mdc`
- **Size**: 298 bytes
- **Lines**: 7
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specific rules for interacting with databases using async libraries within the db directory.
globs: **/db/*.py
---
- Async database libraries like asyncpg or aiomysql
- SQLAlchemy 2.0 (if using ORM features)
- Use dedicated async functions for database and external API operations.
```

## Overview

This file `database-interaction-rules.mdc` is located at `rules/py-fast-api` in the repository.


## Content Analysis

- Total lines: 7
- Non-empty lines: 7
- Average line length: 41 chars

### Sample Content

> ---
> description: Specific rules for interacting with databases using async libraries within the db direc
> globs: **/db/*.py
> ---
> - Async database libraries like asyncpg or aiomysql
> - SQLAlchemy 2.0 (if using ORM features)
> - Use dedicated async functions for database and external API operations.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.446742  
**Words**: ~44  
**Characters**: 298
