# Documentation: nativewind-and-tailwind-css-compatibility.mdc

## File Metadata
- **Path**: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/nativewind-and-tailwind-css-compatibility.mdc`
- **Size**: 479 bytes (0.47 KB)
- **Lines**: 10
- **Words**: 67
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
d75bee815128dd7047f54b3b7ac3276e0935df9c59719b8c6211b70c9cfde254
```

## Original Source

```mdc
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



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 479
- **Line count**: 10
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

