# Documentation: svelte-runes-usage.mdc

## File Metadata

- **Path**: `rules/web-app-optimization-cursorrules-prompt-file/svelte-runes-usage.mdc`
- **Size**: 790 bytes
- **Lines**: 29
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Provides guidelines for using Svelte 5 runes ($state, $derived, $effect, $props, $bindable, $inspect) for reactive state management and lifecycle events.
globs: **/*.svelte
---
- `$state`: Declare reactive state
  typescript
  let count = $state(0);
  
- `$derived`: Compute derived values
  typescript
  let doubled = $derived(count * 2);
  
- `$effect`: Manage side effects and lifecycle
  typescript
  $effect(() => {
    console.log(`Count is now ${count}`);
  });
  
- `$props`: Declare component props
  typescript
  let { optionalProp = 42, requiredProp } = $props();
  
- `$bindable`: Create two-way bindable props
  typescript
  let { bindableProp = $bindable() } = $props();
  
- `$inspect`: Debug reactive state (development only)
  typescript
  $inspect(count);
```

## Overview

This file `svelte-runes-usage.mdc` is located at `rules/web-app-optimization-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 29
- Non-empty lines: 24
- Average line length: 26 chars

### Sample Content

> ---
> description: Provides guidelines for using Svelte 5 runes ($state, $derived, $effect, $props, $binda
> globs: **/*.svelte
> ---
> - `$state`: Declare reactive state
> typescript
> let count = $state(0);
> - `$derived`: Compute derived values
> typescript
> let doubled = $derived(count * 2);


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.708561  
**Words**: ~102  
**Characters**: 790
