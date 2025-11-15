# Documentation: react-component-creation---general.mdc

## File Metadata

- **Path**: `rules/react-components-creation-cursorrules-prompt-file/react-component-creation---general.mdc`
- **Size**: 863 bytes
- **Lines**: 18
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Provides guidelines for creating React components, emphasizing careful planning, existing component checks, and prompt generation.
globs: packages/ui/src/components/**/*.tsx
---
- Carefully consider the component's purpose, functionality, and design.
- Think slowly, step by step, and outline your reasoning.
- Check if a similar component already exists in any of the following locations
  - packages/ui/src/components
  - apps/spa/src/components
- If it doesn't exist, generate a detailed prompt for the component, including:
  - Component name and purpose
  - Desired props and their types
  - Any specific styling or behavior requirements
  - Mention of using Tailwind CSS for styling
  - Request for TypeScript usage
- URL encode the prompt.
- Create a clickable link in this format:
  [ComponentName](https://v0.dev/chat?q={encoded_prompt})
```

## Overview

This file `react-component-creation---general.mdc` is located at `rules/react-components-creation-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 18
- Non-empty lines: 18
- Average line length: 47 chars

### Sample Content

> ---
> description: Provides guidelines for creating React components, emphasizing careful planning, existi
> globs: packages/ui/src/components/**/*.tsx
> ---
> - Carefully consider the component's purpose, functionality, and design.
> - Think slowly, step by step, and outline your reasoning.
> - Check if a similar component already exists in any of the following locations
> - packages/ui/src/components
> - apps/spa/src/components
> - If it doesn't exist, generate a detailed prompt for the component, including:


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.773623  
**Words**: ~115  
**Characters**: 863
