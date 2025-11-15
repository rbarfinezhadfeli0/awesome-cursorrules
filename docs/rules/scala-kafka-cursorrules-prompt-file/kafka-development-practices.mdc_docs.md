# Documentation: kafka-development-practices.mdc

## File Metadata
- **Path**: `rules/scala-kafka-cursorrules-prompt-file/kafka-development-practices.mdc`
- **Size**: 422 bytes (0.41 KB)
- **Lines**: 9
- **Words**: 62
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
dcd5a5e8ea4780cf7db85c034b96914c3ec856e9b0a2183e67bb1121c8bea8af
```

## Original Source

```mdc
---
description: Applies general coding standards and best practices for Kafka development with Scala.
globs: **/*.scala
alwaysApply: true
---
- All topic names config values (Typesafe Config or pure-config).
- Use Format or Codec from the JSON or AVRO or another library that is being used in the project.
- Streams logic must be tested with `TopologyTestDriver` (unit-test) plus an integration test against local Kafka.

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
- **Character count**: 422
- **Line count**: 9
- **Estimated reading time**: 0 minutes

### Content Description
This is a small file with minimal content.


## Performance & Security Notes



## Related Files

Located in directory: `rules/scala-kafka-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

