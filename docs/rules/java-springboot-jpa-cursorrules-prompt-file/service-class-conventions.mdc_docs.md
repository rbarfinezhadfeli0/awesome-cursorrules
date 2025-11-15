# Documentation: service-class-conventions.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/service-class-conventions.mdc`
- **Size**: 945 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Defines the structure and implementation of service classes, enforcing the use of interfaces, ServiceImpl classes, DTOs for data transfer, and transactional management.
globs: **/src/main/java/com/example/services/*.java
---
- Service classes must be of type interface.
- All service class method implementations must be in ServiceImpl classes that implement the service class.
- All ServiceImpl classes must be annotated with @Service.
- All dependencies in ServiceImpl classes must be @Autowired without a constructor, unless specified otherwise.
- Return objects of ServiceImpl methods should be DTOs, not entity classes, unless absolutely necessary.
- For any logic requiring checking the existence of a record, use the corresponding repository method with an appropriate .orElseThrow lambda method.
- For any multiple sequential database executions, must use @Transactional or transactionTemplate, whichever is appropriate.
```

## Overview

This file `service-class-conventions.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 85 chars

### Sample Content

> ---
> description: Defines the structure and implementation of service classes, enforcing the use of inter
> globs: **/src/main/java/com/example/services/*.java
> ---
> - Service classes must be of type interface.
> - All service class method implementations must be in ServiceImpl classes that implement the service
> - All ServiceImpl classes must be annotated with @Service.
> - All dependencies in ServiceImpl classes must be @Autowired without a constructor, unless specified
> - Return objects of ServiceImpl methods should be DTOs, not entity classes, unless absolutely necess
> - For any logic requiring checking the existence of a record, use the corresponding repository metho


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.935258  
**Words**: ~127  
**Characters**: 945
