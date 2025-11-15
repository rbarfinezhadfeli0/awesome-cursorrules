# Documentation: entity-class-conventions.mdc

## File Metadata

- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/entity-class-conventions.mdc`
- **Size**: 643 bytes
- **Lines**: 9
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Sets the standards for entity class design including annotations, ID generation strategies, and relationship configurations for database interaction.
globs: **/src/main/java/com/example/entities/*.java
---
- Must annotate entity classes with @Entity.
- Must annotate entity classes with @Data (from Lombok), unless specified in a prompt otherwise.
- Must annotate entity ID with @Id and @GeneratedValue(strategy=GenerationType.IDENTITY).
- Must use FetchType.LAZY for relationships, unless specified in a prompt otherwise.
- Annotate entity properties properly according to best practices, e.g., @Size, @NotEmpty, @Email, etc.
```

## Overview

This file `entity-class-conventions.mdc` is located at `rules/java-springboot-jpa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 9
- Non-empty lines: 9
- Average line length: 70 chars

### Sample Content

> ---
> description: Sets the standards for entity class design including annotations, ID generation strateg
> globs: **/src/main/java/com/example/entities/*.java
> ---
> - Must annotate entity classes with @Entity.
> - Must annotate entity classes with @Data (from Lombok), unless specified in a prompt otherwise.
> - Must annotate entity ID with @Id and @GeneratedValue(strategy=GenerationType.IDENTITY).
> - Must use FetchType.LAZY for relationships, unless specified in a prompt otherwise.
> - Annotate entity properties properly according to best practices, e.g., @Size, @NotEmpty, @Email, e


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.929465  
**Words**: ~80  
**Characters**: 643
