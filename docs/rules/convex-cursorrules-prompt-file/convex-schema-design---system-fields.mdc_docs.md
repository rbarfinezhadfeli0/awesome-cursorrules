# Documentation: convex-schema-design---system-fields.mdc

## File Metadata

- **Path**: `rules/convex-cursorrules-prompt-file/convex-schema-design---system-fields.mdc`
- **Size**: 409 bytes
- **Lines**: 6
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Enforces the understanding that Convex automatically handles system fields (_id, _creationTime) and that manual index creation for these fields is unnecessary.
globs: **/convex/schema.ts
---
- Understand that Convex automatically generates system fields `_id` and `_creationTime` for every document.
- Do not manually add indices for `_id` and `_creationTime` as they are added automatically.
```

## Overview

This file `convex-schema-design---system-fields.mdc` is located at `rules/convex-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 6
- Non-empty lines: 6
- Average line length: 67 chars

### Sample Content

> ---
> description: Enforces the understanding that Convex automatically handles system fields (_id, _creat
> globs: **/convex/schema.ts
> ---
> - Understand that Convex automatically generates system fields `_id` and `_creationTime` for every d
> - Do not manually add indices for `_id` and `_creationTime` as they are added automatically.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:02.625060  
**Words**: ~55  
**Characters**: 409
