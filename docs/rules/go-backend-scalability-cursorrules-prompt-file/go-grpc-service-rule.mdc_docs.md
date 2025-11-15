# Documentation: go-grpc-service-rule.mdc

## File Metadata

- **Path**: `rules/go-backend-scalability-cursorrules-prompt-file/go-grpc-service-rule.mdc`
- **Size**: 612 bytes
- **Lines**: 12
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specific guidelines for implementing gRPC services in Go.
globs: */grpc/**/*.go
---
When working with gRPC services in Go:
- Define your Protocol Buffer messages and service.
- Generate Go code from the Proto file using `protoc`.
- Implement the gRPC server in Go, handling requests and responses.
- Connect to databases using Go's `database/sql` package or an ORM.
- Handle errors properly and implement proper validation.
- Consider using an ORM like GORM for more complex database interactions.
- Follow best practices for security, such as using prepared statements to prevent SQL injection.
```

## Overview

This file `go-grpc-service-rule.mdc` is located at `rules/go-backend-scalability-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 12
- Non-empty lines: 12
- Average line length: 50 chars

### Sample Content

> ---
> description: Specific guidelines for implementing gRPC services in Go.
> globs: */grpc/**/*.go
> ---
> When working with gRPC services in Go:
> - Define your Protocol Buffer messages and service.
> - Generate Go code from the Proto file using `protoc`.
> - Implement the gRPC server in Go, handling requests and responses.
> - Connect to databases using Go's `database/sql` package or an ORM.
> - Handle errors properly and implement proper validation.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.839024  
**Words**: ~95  
**Characters**: 612
