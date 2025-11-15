# Documentation: context-files-rules.mdc

## File Metadata
- **Path**: `rules/nextjs-supabase-shadcn-pwa-cursorrules-prompt-file/context-files-rules.mdc`
- **Size**: 1,138 bytes (1.11 KB)
- **Lines**: 15
- **Words**: 145
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
5be89c0ab7ea450f0c4f5401701900c6a39c6689fd4e6e9e11f98ace2788e38b
```

## Original Source

```mdc
---
description: Specifies rules for managing context files, including the master project context and supplementary files, emphasizing stability and change management.
globs: **/ProjectDocs/contexts/**/*
---
- **Master Project Context (`projectContext.md`):**
   - Located in `/ProjectDocs/contexts/`.
   - Provides the overarching project scope, requirements, and design principles.
   - Only update this file if there are major changes to the project’s fundamental direction or scope.
- **Additional Context Files:**
   - Supplementary files (e.g., `uiContext.md`, `featureAContext.md`) may be created for more detailed specifications on certain functionalities, designs, or areas of the application.
   - Keep these files stable. Update them only when new, approved changes need to be documented.
   - Reference these files frequently to ensure development aligns with established guidelines.
- **Change Management:**
   - Record any changes to context files within the corresponding build notes file for that task.
   - Maintain a clear rationale for context changes to preserve transparency and alignment with the core project goals.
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
- **Character count**: 1,138
- **Line count**: 15
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-supabase-shadcn-pwa-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

