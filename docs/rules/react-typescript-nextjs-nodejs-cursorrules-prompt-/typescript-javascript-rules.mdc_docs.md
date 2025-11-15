# Documentation: typescript-javascript-rules.mdc

## File Metadata

- **Path**: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/typescript-javascript-rules.mdc`
- **Size**: 1,215 bytes
- **Lines**: 18
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Defines specific coding style and structure for TypeScript and JavaScript files, including function usage, type preferences, and file organization.
globs: **/*.{ts,tsx,js,jsx}
---
- Use "function" keyword for pure functions. Omit semicolons.
- Use TypeScript for all code. Prefer interfaces over types. Avoid enums, use maps.
- File structure: Exported component, subcomponents, helpers, static content, types.
- Avoid unnecessary curly braces in conditional statements.
- For single-line statements in conditionals, omit curly braces.
- Use concise, one-line syntax for simple conditional statements (e.g., if (condition) doSomething()).
- Prioritize error handling and edge cases:
  - Handle errors and edge cases at the beginning of functions.
  - Use early returns for error conditions to avoid deeply nested if statements.
  - Place the happy path last in the function for improved readability.
  - Avoid unnecessary else statements; use if-return pattern instead.
  - Use guard clauses to handle preconditions and invalid states early.
  - Implement proper error logging and user-friendly error messages.
  - Consider using custom error types or error factories for consistent error handling.
```

## Overview

This file `typescript-javascript-rules.mdc` is located at `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-` in the repository.


## Content Analysis

- Total lines: 18
- Non-empty lines: 18
- Average line length: 66 chars

### Sample Content

> ---
> description: Defines specific coding style and structure for TypeScript and JavaScript files, includ
> globs: **/*.{ts,tsx,js,jsx}
> ---
> - Use "function" keyword for pure functions. Omit semicolons.
> - Use TypeScript for all code. Prefer interfaces over types. Avoid enums, use maps.
> - File structure: Exported component, subcomponents, helpers, static content, types.
> - Avoid unnecessary curly braces in conditional statements.
> - For single-line statements in conditionals, omit curly braces.
> - Use concise, one-line syntax for simple conditional statements (e.g., if (condition) doSomething()


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.895742  
**Words**: ~172  
**Characters**: 1,215
