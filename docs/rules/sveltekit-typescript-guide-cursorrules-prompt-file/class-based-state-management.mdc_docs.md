# Documentation: class-based-state-management.mdc

## File Metadata

- **Path**: `rules/sveltekit-typescript-guide-cursorrules-prompt-file/class-based-state-management.mdc`
- **Size**: 529 bytes
- **Lines**: 21
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Enforces the use of classes for complex state management (state machines) in Svelte components. Applies specifically to `.svelte.ts` files.
globs: **/*.svelte.ts
---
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
```

## Overview

This file `class-based-state-management.mdc` is located at `rules/sveltekit-typescript-guide-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 21
- Non-empty lines: 21
- Average line length: 24 chars

### Sample Content

> ---
> description: Enforces the use of classes for complex state management (state machines) in Svelte com
> globs: **/*.svelte.ts
> ---
> - Use classes for complex state management (state machines):
> typescript
> class Counter {
> count = $state(0);
> incrementor = $state(1);
> increment() {


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.069550  
**Words**: ~70  
**Characters**: 529
