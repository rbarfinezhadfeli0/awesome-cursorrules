# Documentation: restcontroller-conventions.mdc

## File Metadata
- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/restcontroller-conventions.mdc`
- **Size**: 856 bytes (0.84 KB)
- **Lines**: 11
- **Words**: 115
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
84af4f00b872e4ef47b317d5fdd0ac93429110e1adc4cb1f233a2fab116d9cbb
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 856
- **Line count**: 11
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/java-springboot-jpa-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

