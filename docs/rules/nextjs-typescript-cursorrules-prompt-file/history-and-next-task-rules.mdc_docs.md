# Documentation: history-and-next-task-rules.mdc

## File Metadata

- **Path**: `rules/nextjs-typescript-cursorrules-prompt-file/history-and-next-task-rules.mdc`
- **Size**: 799 bytes
- **Lines**: 13
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `history-and-next-task-rules.mdc` is located at `rules/nextjs-typescript-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 13
- Non-empty lines: 13
- Average line length: 60 chars

### Sample Content

> ---
> description: Specifies the format for ending responses, including a summary of requirements, code wr
> globs: *
> ---
> - Consider the entire chat session, and end your response as follows:
> """
> History: complete, concise, and compressed summary of ALL requirements and ALL code you’ve written
> Source Tree: (sample, replace emoji)
> (:floppy_disk:=saved: link to file, :warning:=unsaved but named snippet, :ghost:=no filename) file.e
> (:white_check_mark:=finished, :o:=has TODO, :red_circle:=otherwise incomplete) symbol:red_circle: gl


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.249375  
**Words**: ~98  
**Characters**: 797
