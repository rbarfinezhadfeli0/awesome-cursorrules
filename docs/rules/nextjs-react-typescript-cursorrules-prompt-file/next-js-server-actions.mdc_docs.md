# Documentation: next-js-server-actions.mdc

## File Metadata
- **Path**: `rules/nextjs-react-typescript-cursorrules-prompt-file/next-js-server-actions.mdc`
- **Size**: 1,219 bytes (1.19 KB)
- **Lines**: 16
- **Words**: 174
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
8035581e331c95d5065cd58b6de6ca4b7b5c2b88f09e286ed4f32858477a4d6f
```

## Original Source

```mdc
---
description: Specific guidelines for Next.js server actions, including error modeling, validation, and usage of next-safe-action.
globs: app/**/*.{ts,js,jsx,tsx}
---
- Model expected errors as return values: Avoid using try/catch for expected errors in Server Actions. Use useActionState to manage these errors and return them to the client.
- Use error boundaries for unexpected errors: Implement error boundaries using error.tsx and global-error.tsx files to handle unexpected errors and provide a fallback UI.
- Use useActionState with react-hook-form for form validation.
- Code in services/ dir always throw user-friendly errors that tanStackQuery can catch and show to the user.
- Use next-safe-action for all server actions:
  - Implement type-safe server actions with proper validation.
  - Utilize the action function from next-safe-action for creating actions.
  - Define input schemas using Zod for robust type checking and validation.
  - Handle errors gracefully and return appropriate responses.
  - Use import type { ActionResponse } from '@/types/actions'
  - Ensure all server actions return the ActionResponse type
  - Implement consistent error handling and success responses using ActionResponse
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
- **Character count**: 1,219
- **Line count**: 16
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/nextjs-react-typescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

