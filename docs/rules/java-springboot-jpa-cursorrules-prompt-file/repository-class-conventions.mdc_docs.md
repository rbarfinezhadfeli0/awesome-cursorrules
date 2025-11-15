# Documentation: repository-class-conventions.mdc

## File Metadata
- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/repository-class-conventions.mdc`
- **Size**: 715 bytes (0.70 KB)
- **Lines**: 10
- **Words**: 103
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
b24695587bd858ee11412e298ee87bca4a72e0230f99d804613258e607390da5
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 715
- **Line count**: 10
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/java-springboot-jpa-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

