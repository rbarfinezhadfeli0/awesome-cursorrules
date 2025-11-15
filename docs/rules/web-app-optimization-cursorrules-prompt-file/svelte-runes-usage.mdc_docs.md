# Documentation: svelte-runes-usage.mdc

## File Metadata
- **Path**: `rules/web-app-optimization-cursorrules-prompt-file/svelte-runes-usage.mdc`
- **Size**: 790 bytes (0.77 KB)
- **Lines**: 29
- **Words**: 86
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
9aacf1ca3ac67a12d9a63e6fcc10dff60cffbbec98cad2ee313d0f0d2611bb55
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 790
- **Line count**: 29
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/web-app-optimization-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

