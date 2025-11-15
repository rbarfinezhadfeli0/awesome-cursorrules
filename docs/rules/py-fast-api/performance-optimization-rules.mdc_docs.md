# Documentation: performance-optimization-rules.mdc

## File Metadata
- **Path**: `rules/py-fast-api/performance-optimization-rules.mdc`
- **Size**: 742 bytes (0.72 KB)
- **Lines**: 12
- **Words**: 94
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
7af72dbd8f678e2bb1e48bea04b944cad3b6b6ea43606dedbaa9d8045d79f097
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 742
- **Line count**: 12
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/py-fast-api/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

