# Documentation: entity-class-conventions.mdc

## File Metadata
- **Path**: `rules/java-springboot-jpa-cursorrules-prompt-file/entity-class-conventions.mdc`
- **Size**: 643 bytes (0.63 KB)
- **Lines**: 9
- **Words**: 84
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
19ace83f26e683a29d37dbd36036cb59f0b446e58d26d0e1b1022e26b4df3b7b
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 643
- **Line count**: 9
- **Estimated reading time**: 0 minutes

### Content Description
This is a small file with minimal content.


## Performance & Security Notes



## Related Files

Located in directory: `rules/java-springboot-jpa-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

