# Documentation: database-interaction-best-practices.mdc

## File Metadata

- **Path**: `rules/go-backend-scalability-cursorrules-prompt-file/database-interaction-best-practices.mdc`
- **Size**: 402 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Best practices when interacting with databases in backend Go code.
globs: */db/**/*.go
---
When interacting with databases:
- Use prepared statements to prevent SQL injection.
- Handle database errors gracefully.
- Consider using an ORM for complex queries and data modeling.
- Close database connections when they are no longer needed.
- Use connection pooling to improve performance.
```

## Overview

This file `database-interaction-best-practices.mdc` is located at `rules/go-backend-scalability-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 39 chars

### Sample Content

> ---
> description: Best practices when interacting with databases in backend Go code.
> globs: */db/**/*.go
> ---
> When interacting with databases:
> - Use prepared statements to prevent SQL injection.
> - Handle database errors gracefully.
> - Consider using an ORM for complex queries and data modeling.
> - Close database connections when they are no longer needed.
> - Use connection pooling to improve performance.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.837825  
**Words**: ~60  
**Characters**: 402
