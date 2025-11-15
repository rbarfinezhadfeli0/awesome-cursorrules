# Documentation: spring-boot-configuration.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/spring-boot-configuration.mdc`
- **Size**: 932 bytes
- **Lines**: 11
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Governs application logic design in Spring Boot projects, defining the roles and responsibilities of RestControllers, Services, Repositories, and DTOs.
globs: **/src/main/java/**/*
---
- Framework: Java Spring Boot 3 Maven with Java 17 Dependencies: Spring Web, Spring Data JPA, Thymeleaf, Lombok, PostgreSQL driver
- All request and response handling must be done only in RestController.
- All database operation logic must be done in ServiceImpl classes, which must use methods provided by Repositories.
- RestControllers cannot autowire Repositories directly unless absolutely beneficial to do so.
- ServiceImpl classes cannot query the database directly and must use Repositories methods, unless absolutely necessary.
- Data carrying between RestControllers and ServiceImpl classes, and vice versa, must be done only using DTOs.
- Entity classes must be used only to carry data out of database query executions.
```

## Overview

This file `spring-boot-configuration.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 11
- Non-empty lines: 11
- Average line length: 83 chars

### Sample Content

> ---
> description: Governs application logic design in Spring Boot projects, defining the roles and respon
> globs: **/src/main/java/**/*
> ---
> - Framework: Java Spring Boot 3 Maven with Java 17 Dependencies: Spring Web, Spring Data JPA, Thymel
> - All request and response handling must be done only in RestController.
> - All database operation logic must be done in ServiceImpl classes, which must use methods provided 
> - RestControllers cannot autowire Repositories directly unless absolutely beneficial to do so.
> - ServiceImpl classes cannot query the database directly and must use Repositories methods, unless a
> - Data carrying between RestControllers and ServiceImpl classes, and vice versa, must be done only u


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.936408  
**Words**: ~134  
**Characters**: 932
