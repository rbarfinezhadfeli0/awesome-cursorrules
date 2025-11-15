# Documentation: svelte-state-management.mdc

## File Metadata

- **Path**: `rules/sveltekit-tailwindcss-typescript-cursorrules-promp/svelte-state-management.mdc`
- **Size**: 730 bytes
- **Lines**: 25
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Defines the state management approach in Svelte, recommending Svelte stores for global state. It promotes using the '$' prefix and reactive declarations and statements.
globs: **/*.svelte
---
- State Management
  - Use Svelte stores for global state:
    typescript
    import { writable } from 'svelte/store';
    export const myStore = writable(initialValue);
    
  - Access store values in components with the $ prefix:
    svelte
    <p>{$myStore}</p>
    
- Reactivity
  - Use reactive declarations for derived values:
    svelte
    $: derivedValue = someValue * 2;
    
  - Use reactive statements for side effects:
    svelte
    $: {
      console.log(someValue);
      updateSomething(someValue);
    }
```

## Overview

This file `svelte-state-management.mdc` is located at `rules/sveltekit-tailwindcss-typescript-cursorrules-promp` in the repository.


## Content Analysis

- Total lines: 25
- Non-empty lines: 22
- Average line length: 28 chars

### Sample Content

> ---
> description: Defines the state management approach in Svelte, recommending Svelte stores for global 
> globs: **/*.svelte
> ---
> - State Management
> - Use Svelte stores for global state:
> typescript
> import { writable } from 'svelte/store';
> export const myStore = writable(initialValue);
> - Access store values in components with the $ prefix:


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.030442  
**Words**: ~92  
**Characters**: 730
