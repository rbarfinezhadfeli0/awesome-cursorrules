# Documentation: typescript-rules-for-svelte-components.mdc

## File Metadata

- **Path**: `rules/web-app-optimization-cursorrules-prompt-file/typescript-rules-for-svelte-components.mdc`
- **Size**: 1,025 bytes
- **Lines**: 34
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `typescript-rules-for-svelte-components.mdc` is located at `rules/web-app-optimization-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 34
- Non-empty lines: 33
- Average line length: 29 chars

### Sample Content

> ---
> description: Enforces TypeScript best practices within Svelte component logic files, including inter
> globs: **/*.svelte.ts
> ---
> - Use TypeScript for all code; prefer interfaces over types.
> - Avoid enums; use const objects instead.
> - Use functional components with TypeScript interfaces for props.
> - Enable strict mode in TypeScript for better type safety.
> - State Management:
> - Use classes for complex state management (state machines):


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.716937  
**Words**: ~129  
**Characters**: 1,025
