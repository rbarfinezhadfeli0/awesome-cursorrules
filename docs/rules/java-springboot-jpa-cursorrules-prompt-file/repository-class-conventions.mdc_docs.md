# Documentation: repository-class-conventions.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/repository-class-conventions.mdc`
- **Size**: 715 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Governs the structure and functionality of repository classes, emphasizing the use of JpaRepository, JPQL queries, and EntityGraphs to prevent N+1 problems.
globs: **/src/main/java/com/example/repositories/*.java
---
- Must annotate repository classes with @Repository.
- Repository classes must be of type interface.
- Must extend JpaRepository with the entity and entity ID as parameters, unless specified in a prompt otherwise.
- Must use JPQL for all @Query type methods, unless specified in a prompt otherwise.
- Must use @EntityGraph(attributePaths={"relatedEntity"}) in relationship queries to avoid the N+1 problem.
- Must use a DTO as The data container for multi-join queries with @Query.
```

## Overview

This file `repository-class-conventions.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 70 chars

### Sample Content

> ---
> description: Governs the structure and functionality of repository classes, emphasizing the use of J
> globs: **/src/main/java/com/example/repositories/*.java
> ---
> - Must annotate repository classes with @Repository.
> - Repository classes must be of type interface.
> - Must extend JpaRepository with the entity and entity ID as parameters, unless specified in a promp
> - Must use JPQL for all @Query type methods, unless specified in a prompt otherwise.
> - Must use @EntityGraph(attributePaths={"relatedEntity"}) in relationship queries to avoid the N+1 p
> - Must use a DTO as The data container for multi-join queries with @Query.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.932747  
**Words**: ~100  
**Characters**: 715
