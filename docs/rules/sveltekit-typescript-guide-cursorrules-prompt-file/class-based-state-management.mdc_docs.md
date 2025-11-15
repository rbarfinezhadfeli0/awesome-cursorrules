# Documentation: class-based-state-management.mdc

## File Metadata
- **Path**: `rules/sveltekit-typescript-guide-cursorrules-prompt-file/class-based-state-management.mdc`
- **Size**: 529 bytes (0.52 KB)
- **Lines**: 21
- **Words**: 62
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
fa4075c2b018f34e9b2e4a7d808beed08ea63e0b97ebc9af83a1bfa6af714e6e
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 529
- **Line count**: 21
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/sveltekit-typescript-guide-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

