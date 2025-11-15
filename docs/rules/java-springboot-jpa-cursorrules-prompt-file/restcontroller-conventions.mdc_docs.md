# Documentation: restcontroller-conventions.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/restcontroller-conventions.mdc`
- **Size**: 856 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specifies standards for RestController classes, including API route mappings, HTTP method annotations, dependency injection, and error handling with ApiResponse and GlobalExceptionHandler.
globs: **/src/main/java/com/example/controllers/*.java
---
- Must annotate controller classes with @RestController.
- Must specify class-level API routes with @RequestMapping, e.g. ("/api/user").
- Class methods must use best practice HTTP method annotations, e.g, create = @postMapping("/create"), etc.
- All dependencies in class methods must be @Autowired without a constructor, unless specified otherwise.
- Methods return objects must be of type Response Entity of type ApiResponse.
- All class method logic must be implemented in a try..catch block(s).
- Caught errors in catch blocks must be handled by the Custom GlobalExceptionHandler class.
```

## Overview

This file `restcontroller-conventions.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 76 chars

### Sample Content

> ---
> description: Specifies standards for RestController classes, including API route mappings, HTTP meth
> globs: **/src/main/java/com/example/controllers/*.java
> ---
> - Must annotate controller classes with @RestController.
> - Must specify class-level API routes with @RequestMapping, e.g. ("/api/user").
> - Class methods must use best practice HTTP method annotations, e.g, create = @postMapping("/create"
> - All dependencies in class methods must be @Autowired without a constructor, unless specified other
> - Methods return objects must be of type Response Entity of type ApiResponse.
> - All class method logic must be implemented in a try..catch block(s).


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.934032  
**Words**: ~112  
**Characters**: 856
