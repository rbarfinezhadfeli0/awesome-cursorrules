# Documentation: general-scala-clean-code.mdc

## File Metadata

- **Path**: `rules/scala-kafka-cursorrules-prompt-file/general-scala-clean-code.mdc`
- **Size**: 800 bytes
- **Lines**: 15
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `general-scala-clean-code.mdc` is located at `rules/scala-kafka-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 15
- Non-empty lines: 14
- Average line length: 52 chars

### Sample Content

> ---
> description: Applies clean-code guidelines for Scala 3.
> globs: **/*.scala
> alwaysApply: true
> ---
> - Declare vals/vars as close as possible to first use.
> - Name length should be proportional to scope: 1-2 chars allowed only inside small lambdas.
> - Avoid nested for-comprehensions deeper than two levels; factor out steps into helpers.
> - Split a single source file by responsibility.
> - Use *tail-rec* optimisation (`@tailrec`) where appropriate.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.908105  
**Words**: ~124  
**Characters**: 800
