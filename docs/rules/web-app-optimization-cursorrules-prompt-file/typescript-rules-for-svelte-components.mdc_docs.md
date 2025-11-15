# Documentation: typescript-rules-for-svelte-components.mdc

## File Metadata
- **Path**: `rules/web-app-optimization-cursorrules-prompt-file/typescript-rules-for-svelte-components.mdc`
- **Size**: 1,025 bytes (1.00 KB)
- **Lines**: 34
- **Words**: 114
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
23431a46c1bf805c9569e9bdc1559ea28c80a1e210f5d5663b17fd5c3ee189df
```

## Original Source

```mdc
---
description: Enforces TypeScript best practices within Svelte component logic files, including interface usage, avoiding enums, and strict mode.
globs: **/*.svelte.ts
---
- Use TypeScript for all code; prefer interfaces over types.
- Avoid enums; use const objects instead.
- Use functional components with TypeScript interfaces for props.
- Enable strict mode in TypeScript for better type safety.
- State Management:
  - Use classes for complex state management (state machines):
    typescript
    // counter.svelte.ts
    class Counter {
      count = $state(0);
      incrementor = $state(1);
      increment() {
        this.count += this.incrementor;
      }
      resetCount() {
        this.count = 0;
      }
      resetIncrementor() {
        this.incrementor = 1;
      }
    }
    export const counter = new Counter();
    
- State Management Example Usage:
  svelte
  <br />
  import { counter } from './counter.svelte.ts';
  <br />
  <button on:click={() => counter.increment()}>
    Count: {counter.count}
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
- **Character count**: 1,025
- **Line count**: 34
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/web-app-optimization-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

