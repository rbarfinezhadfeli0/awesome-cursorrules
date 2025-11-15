# Documentation: general-scala-clean-code.mdc

## File Metadata
- **Path**: `rules/scala-kafka-cursorrules-prompt-file/general-scala-clean-code.mdc`
- **Size**: 800 bytes (0.78 KB)
- **Lines**: 15
- **Words**: 118
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
b8e50c9ff735d5812b6dc520905262f48b2fec44079ed49be15d677a2d5ba7e0
```

## Original Source

```mdc
---
description: Applies clean-code guidelines for Scala 3.
globs: **/*.scala
alwaysApply: true
---
- Declare vals/vars as close as possible to first use.
- Name length should be proportional to scope: 1-2 chars allowed only inside small lambdas.
- Avoid nested for-comprehensions deeper than two levels; factor out steps into helpers.
- Split a single source file by responsibility.
- Use *tail-rec* optimisation (`@tailrec`) where appropriate.
- Prefer *immutable* collections and avoid mutation during iteration.
- When interop with Java forces mutability, wrap it in a pure facade with the use of .asScala, to retain functional API.
- When something is nullable, wrap it into an Option, to retain functional API.
- Keep cyclomatic complexity below 10 for any method; IDE inspections should warn.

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
- **Character count**: 800
- **Line count**: 15
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/scala-kafka-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

