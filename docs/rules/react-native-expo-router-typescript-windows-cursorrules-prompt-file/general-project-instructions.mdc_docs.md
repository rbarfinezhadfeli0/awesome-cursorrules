# Documentation: general-project-instructions.mdc

## File Metadata
- **Path**: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/general-project-instructions.mdc`
- **Size**: 1,041 bytes (1.02 KB)
- **Lines**: 20
- **Words**: 143
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
19ba7c8832cb5c6fdbb366254421a2d62a2f9e9cf09aa7de3597e0b4faf8be55
```

## Original Source

```mdc
---
description: Provides general instructions for project management, including terminal commands, package management, and file operations.
globs: *.*
---
- Use PowerShell for terminal commands.
- Before installing a new package, check if it's already installed:
  Get-ChildItem -Recurse -Filter package-name
- If installed, upgrade using:
  expo upgrade <package-name>
  or
  npm install <package-name>
  if not supported by Expo.
- Use PowerShell commands to manage the project, e.g., moving and renaming files:
  Move-Item -Path .\old\path\file.txt -Destination .\new\path\newname.txt
- If unsure about the current structure or details, use PowerShell to list out necessary information:
  Get-ChildItem -Recurse
- Utilize official Expo libraries and upgrade them using Expo's commands.
- Avoid deleting existing functionality or files without a valid reason.
- Follow the recommended folder structure and maintain organized code for scalability and readability.
- Implement navigation using Expo Router for clean and declarative routing.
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
- **Character count**: 1,041
- **Line count**: 20
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

