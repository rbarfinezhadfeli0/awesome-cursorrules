# Documentation: react-component-adaptation---post-generation-spa.mdc

## File Metadata

- **Path**: `rules/react-components-creation-cursorrules-prompt-file/react-component-adaptation---post-generation-spa.mdc`
- **Size**: 542 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Specifies steps to adapt generated React components to the SPA project structure after initial creation.
globs: apps/spa/src/components/**/*.tsx
---
- After generating, adapt the component to fit our project structure:
  - Import
    - common shadcn/ui components from <ui_package_alias>@repo/ui/components/ui/</ui_package_alias>
    - app specific components from <app_package_alias>@/components</app_package_alias>
  - Ensure it follows our existing component patterns
  - Add any necessary custom logic or state management
```

## Overview

This file `react-component-adaptation---post-generation-spa.mdc` is located at `rules/react-components-creation-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 53 chars

### Sample Content

> ---
> description: Specifies steps to adapt generated React components to the SPA project structure after 
> globs: apps/spa/src/components/**/*.tsx
> ---
> - After generating, adapt the component to fit our project structure:
> - Import
> - common shadcn/ui components from <ui_package_alias>@repo/ui/components/ui/</ui_package_alias>
> - app specific components from <app_package_alias>@/components</app_package_alias>
> - Ensure it follows our existing component patterns
> - Add any necessary custom logic or state management


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.771330  
**Words**: ~62  
**Characters**: 542
