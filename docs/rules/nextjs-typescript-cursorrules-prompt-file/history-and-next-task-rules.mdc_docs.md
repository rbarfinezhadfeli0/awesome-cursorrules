# Documentation: history-and-next-task-rules.mdc

## File Metadata
- **Path**: `rules/nextjs-typescript-cursorrules-prompt-file/history-and-next-task-rules.mdc`
- **Size**: 797 bytes (0.78 KB)
- **Lines**: 13
- **Words**: 106
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
501cdb3d4976e5c0ead94784b8cd25361307ff6dceb1c1304fe25a18c327ffae
```

## Original Source

```mdc
---
description: Specifies the format for ending responses, including a summary of requirements, code written, source tree, and next task, applying to all files.
globs: *
---
- Consider the entire chat session, and end your response as follows:
  """
  History: complete, concise, and compressed summary of ALL requirements and ALL code you’ve written
  Source Tree: (sample, replace emoji)
  (:floppy_disk:=saved: link to file, :warning:=unsaved but named snippet, :ghost:=no filename) file.ext:package: Class (if exists)
  (:white_check_mark:=finished, :o:=has TODO, :red_circle:=otherwise incomplete) symbol:red_circle: global symbol
  etc.etc.
  Next Task: NOT finished=short description of next task FINISHED=list EXPERT SPECIALIST suggestions for enhancements/performance improvements.
  """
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
- **Character count**: 797
- **Line count**: 13
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-typescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

