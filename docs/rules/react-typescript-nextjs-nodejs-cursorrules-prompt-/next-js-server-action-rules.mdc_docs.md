# Documentation: next-js-server-action-rules.mdc

## File Metadata
- **Path**: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/next-js-server-action-rules.mdc`
- **Size**: 1,897 bytes (1.85 KB)
- **Lines**: 35
- **Words**: 236
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
fcea496825b79f52b714a66afcb94d2def36f2e56d0da846b9e6f718393e6205
```

## Original Source

```mdc
---
description: Specifies guidelines for Next.js server actions, including type-safe implementation, validation with Zod, error handling, and the required ActionResponse type.
globs: app/actions/**/*.{ts,tsx}
---
- Model expected errors as return values: Avoid using try/catch for expected errors in Server Actions. Use useActionState to manage these errors and return them to the client.
- Use error boundaries for unexpected errors: Implement error boundaries using error.tsx and global-error.tsx files to handle unexpected errors and provide a fallback UI.
- Use useActionState with react-hook-form for form validation.
- Code in services/ dir always throw user-friendly errors that tanStackQuery can catch and show to the user.
- Use next-safe-action for all server actions:
  - Implement type-safe server actions with proper validation.
  - Utilize the `action` function from next-safe-action for creating actions.
  - Define input schemas using Zod for robust type checking and validation.
  - Handle errors gracefully and return appropriate responses.
  - Use import type { ActionResponse } from '@/types/actions'
  - Ensure all server actions return the ActionResponse type
  - Implement consistent error handling and success responses using ActionResponse
  - Example:
    typescript
    'use server'
    import { createSafeActionClient } from 'next-safe-action'
    import { z } from 'zod'
    import type { ActionResponse } from '@/app/actions/actions'
    const schema = z.object({
      value: z.string()
    })
    export const someAction = createSafeActionClient()
      .schema(schema)
      .action(async (input): Promise => {
        try {
          // Action logic here
          return { success: true, data: /* result */ }
        } catch (error) {
          return { success: false, error: error instanceof AppError ? error : appErrors.UNEXPECTED_ERROR, }
        }
      })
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
- **Character count**: 1,897
- **Line count**: 35
- **Estimated reading time**: 1 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

