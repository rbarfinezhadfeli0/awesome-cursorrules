# Documentation: next-js-server-action-rules.mdc

## File Metadata

- **Path**: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/next-js-server-action-rules.mdc`
- **Size**: 1,897 bytes
- **Lines**: 35
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `next-js-server-action-rules.mdc` is located at `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-` in the repository.


## Content Analysis

- Total lines: 35
- Non-empty lines: 35
- Average line length: 53 chars

### Sample Content

> ---
> description: Specifies guidelines for Next.js server actions, including type-safe implementation, va
> globs: app/actions/**/*.{ts,tsx}
> ---
> - Model expected errors as return values: Avoid using try/catch for expected errors in Server Action
> - Use error boundaries for unexpected errors: Implement error boundaries using error.tsx and global-
> - Use useActionState with react-hook-form for form validation.
> - Code in services/ dir always throw user-friendly errors that tanStackQuery can catch and show to t
> - Use next-safe-action for all server actions:
> - Implement type-safe server actions with proper validation.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.893077  
**Words**: ~251  
**Characters**: 1,897
