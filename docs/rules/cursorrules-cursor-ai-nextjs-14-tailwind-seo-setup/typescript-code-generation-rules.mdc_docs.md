# Documentation: typescript-code-generation-rules.mdc

## File Metadata
- **Path**: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/typescript-code-generation-rules.mdc`
- **Size**: 1,850 bytes (1.81 KB)
- **Lines**: 51
- **Words**: 219
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
134ec75a769cadee90b4e92cb6310e8e1bef7cefc785e0fc06e51ff52de0ffd7
```

## Original Source

```mdc
---
description: Rules for generating TypeScript code in Next.js 14 components, including component definition syntax, props definitions, and named/default exports.
globs: **/*.tsx
---
- Always use TypeScript for type safety. Provide appropriate type definitions and interfaces.
- Implement components as functional components, using hooks when state management is required.
- Provide clear, concise comments explaining complex logic or design decisions.
- Suggest appropriate file structure and naming conventions aligned with Next.js 14 best practices.
- Use the `'use client'` directive only when creating Client Components.
- Employ the following component definition syntax in .tsx files, allowing TypeScript to infer the return type:
  tsx
  const ComponentName = () => {
    // Component logic
  };
  
- For props, use interface definitions:
  tsx
  interface ComponentNameProps {
    // Props definition
  }
  const ComponentName = ({ prop1, prop2 }: ComponentNameProps) => {
    // Component logic
  };
  
- Use named exports for components in .tsx files:
  tsx
  export const ComponentName = () => {
    // Component logic
  };
  
- For page components, use default exports in .tsx files:
  tsx
  const Page = () => {
    // Page component logic
  };
  export default Page;
  
- If explicit typing is needed, prefer `React.FC` or `React.ReactNode`:
  tsx
  import React from 'react';
  const ComponentName: React.FC = () => {
    // Component logic
  };
  // OR
  const ComponentName = (): React.ReactNode => {
    // Component logic
  };
  
- When defining React components, avoid unnecessary type annotations and let TypeScript infer types when possible.
- Use `React.FC` or `React.ReactNode` for explicit typing only when necessary, avoiding `JSX.Element`.
- Write clean, concise component definitions without redundant type annotations.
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
- **Character count**: 1,850
- **Line count**: 51
- **Estimated reading time**: 1 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/cursorrules-cursor-ai-nextjs-14-tailwind-seo-setup/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

