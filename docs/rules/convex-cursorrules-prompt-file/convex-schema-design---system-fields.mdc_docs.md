# Documentation: convex-schema-design---system-fields.mdc

## File Metadata
- **Path**: `rules/convex-cursorrules-prompt-file/convex-schema-design---system-fields.mdc`
- **Size**: 409 bytes (0.40 KB)
- **Lines**: 6
- **Words**: 53
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
99815adcab1218927cdd57d616aac2b88860e85ee49dbe63bb8f3222ebd9e9ac
```

## Original Source

```mdc
---
description: Enforces the understanding that Convex automatically handles system fields (_id, _creationTime) and that manual index creation for these fields is unnecessary.
globs: **/convex/schema.ts
---
- Understand that Convex automatically generates system fields `_id` and `_creationTime` for every document.
- Do not manually add indices for `_id` and `_creationTime` as they are added automatically.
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
- **Character count**: 409
- **Line count**: 6
- **Estimated reading time**: 0 minutes

### Content Description
This is a small file with minimal content.


## Performance & Security Notes



## Related Files

Located in directory: `rules/convex-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

