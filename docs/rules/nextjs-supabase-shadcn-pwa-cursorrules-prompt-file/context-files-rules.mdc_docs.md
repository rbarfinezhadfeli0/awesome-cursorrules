# Documentation: context-files-rules.mdc

## File Metadata

- **Path**: `rules/nextjs-supabase-shadcn-pwa-cursorrules-prompt-file/context-files-rules.mdc`
- **Size**: 1,140 bytes
- **Lines**: 15
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `context-files-rules.mdc` is located at `rules/nextjs-supabase-shadcn-pwa-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 15
- Non-empty lines: 15
- Average line length: 74 chars

### Sample Content

> ---
> description: Specifies rules for managing context files, including the master project context and su
> globs: **/ProjectDocs/contexts/**/*
> ---
> - **Master Project Context (`projectContext.md`):**
> - Located in `/ProjectDocs/contexts/`.
> - Provides the overarching project scope, requirements, and design principles.
> - Only update this file if there are major changes to the project’s fundamental direction or scope.
> - **Additional Context Files:**
> - Supplementary files (e.g., `uiContext.md`, `featureAContext.md`) may be created for more detailed 


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.198724  
**Words**: ~151  
**Characters**: 1,138
