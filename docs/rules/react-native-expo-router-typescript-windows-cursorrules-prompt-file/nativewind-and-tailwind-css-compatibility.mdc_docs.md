# Documentation: nativewind-and-tailwind-css-compatibility.mdc

## File Metadata

- **Path**: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/nativewind-and-tailwind-css-compatibility.mdc`
- **Size**: 479 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Provides specific version compatibility notes for NativeWind and Tailwind CSS to prevent common installation errors.
globs: package.json
---
- NativeWind and Tailwind CSS compatibility:
  - Use nativewind@2.0.11 with tailwindcss@3.3.2.
  - Higher versions may cause 'process(css).then(cb)' errors.
  - If errors occur, remove both packages and reinstall specific versions:
    npm remove nativewind tailwindcss
    npm install nativewind@2.0.11 tailwindcss@3.3.2
```

## Overview

This file `nativewind-and-tailwind-css-compatibility.mdc` is located at `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 47 chars

### Sample Content

> ---
> description: Provides specific version compatibility notes for NativeWind and Tailwind CSS to preven
> globs: package.json
> ---
> - NativeWind and Tailwind CSS compatibility:
> - Use nativewind@2.0.11 with tailwindcss@3.3.2.
> - Higher versions may cause 'process(css).then(cb)' errors.
> - If errors occur, remove both packages and reinstall specific versions:
> npm remove nativewind tailwindcss
> npm install nativewind@2.0.11 tailwindcss@3.3.2


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.827065  
**Words**: ~57  
**Characters**: 479
