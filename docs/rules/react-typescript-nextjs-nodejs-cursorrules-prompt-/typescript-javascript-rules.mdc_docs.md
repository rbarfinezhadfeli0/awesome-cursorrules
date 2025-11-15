# Documentation: typescript-javascript-rules.mdc

## File Metadata
- **Path**: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/typescript-javascript-rules.mdc`
- **Size**: 1,215 bytes (1.19 KB)
- **Lines**: 18
- **Words**: 164
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
8df9198c1c461953fc42207a0cb532d8f6243f8ae2e42a33f64a4fd01c72de48
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 1,215
- **Line count**: 18
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/react-typescript-nextjs-nodejs-cursorrules-prompt-/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

