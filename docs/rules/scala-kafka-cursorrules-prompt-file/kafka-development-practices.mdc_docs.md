# Documentation: kafka-development-practices.mdc

## File Metadata

- **Path**: `rules/scala-kafka-cursorrules-prompt-file/kafka-development-practices.mdc`
- **Size**: 422 bytes
- **Lines**: 9
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies general coding standards and best practices for Kafka development with Scala.
globs: **/*.scala
alwaysApply: true
---
- All topic names config values (Typesafe Config or pure-config).
- Use Format or Codec from the JSON or AVRO or another library that is being used in the project.
- Streams logic must be tested with `TopologyTestDriver` (unit-test) plus an integration test against local Kafka.

```

## Overview

This file `kafka-development-practices.mdc` is located at `rules/scala-kafka-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 9
- Non-empty lines: 8
- Average line length: 46 chars

### Sample Content

> ---
> description: Applies general coding standards and best practices for Kafka development with Scala.
> globs: **/*.scala
> alwaysApply: true
> ---
> - All topic names config values (Typesafe Config or pure-config).
> - Use Format or Codec from the JSON or AVRO or another library that is being used in the project.
> - Streams logic must be tested with `TopologyTestDriver` (unit-test) plus an integration test agains


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.911491  
**Words**: ~65  
**Characters**: 422
