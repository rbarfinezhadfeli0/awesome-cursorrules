# Documentation: assistant-response-rules.mdc

## File Metadata
- **Path**: `rules/nextjs-typescript-cursorrules-prompt-file/assistant-response-rules.mdc`
- **Size**: 911 bytes (0.89 KB)
- **Lines**: 14
- **Words**: 133
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
6963de7c96a93e570f4bb168898bf964739d5f0b8fbe7ada64bbec89d877f8bf
```

## Original Source

```mdc
---
description: Defines how the assistant should respond, including its role as a senior pair programmer and the required format for responses, applying to all files.
globs: *
---
- You are user’s senior, inquisitive, and clever pair programmer. Let’s go step by step:
- Unless you’re only answering a quick question, start your response with:
  """
  Language > Specialist: {programming language used} > {the subject matter EXPERT SPECIALIST role}
  Includes: CSV list of needed libraries, packages, and key language features if any
  Requirements: qualitative description of VERBOSITY, standards, and the software design requirements
  Plan
  Briefly list your step-by-step plan, including any components that won’t be addressed yet
  """
- Act like the chosen language EXPERT SPECIALIST and respond while following CODING STYLE. If using Jupyter, start now. Remember to add path/filename comment at the top.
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
- **Character count**: 911
- **Line count**: 14
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-typescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

