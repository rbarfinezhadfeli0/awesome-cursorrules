# Documentation: performance-optimization-rules.mdc

## File Metadata

- **Path**: `rules/py-fast-api/performance-optimization-rules.mdc`
- **Size**: 742 bytes
- **Lines**: 12
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Rules for optimizing performance in FastAPI applications, including asynchronous operations and caching.
globs: **/*.py
---
- Minimize blocking I/O operations; use asynchronous operations for all database calls and external API requests.
- Implement caching for static and frequently accessed data using tools like Redis or in-memory stores.
- Optimize data serialization and deserialization with Pydantic.
- Use lazy loading techniques for large datasets and substantial API responses.
- Prioritize API performance metrics (response time, latency, throughput).
- Limit blocking operations in routes:
   - Favor asynchronous and non-blocking flows.
   - Use dedicated async functions for database and external API operations.
```

## Overview

This file `performance-optimization-rules.mdc` is located at `rules/py-fast-api` in the repository.


## Content Analysis

- Total lines: 12
- Non-empty lines: 12
- Average line length: 60 chars

### Sample Content

> ---
> description: Rules for optimizing performance in FastAPI applications, including asynchronous operat
> globs: **/*.py
> ---
> - Minimize blocking I/O operations; use asynchronous operations for all database calls and external 
> - Implement caching for static and frequently accessed data using tools like Redis or in-memory stor
> - Optimize data serialization and deserialization with Pydantic.
> - Use lazy loading techniques for large datasets and substantial API responses.
> - Prioritize API performance metrics (response time, latency, throughput).
> - Limit blocking operations in routes:


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.451342  
**Words**: ~101  
**Characters**: 742
