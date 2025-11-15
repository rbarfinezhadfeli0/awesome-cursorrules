# Documentation: general-project-instructions.mdc

## File Metadata

- **Path**: `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file/general-project-instructions.mdc`
- **Size**: 1,041 bytes
- **Lines**: 20
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `general-project-instructions.mdc` is located at `rules/react-native-expo-router-typescript-windows-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 20
- Non-empty lines: 20
- Average line length: 51 chars

### Sample Content

> ---
> description: Provides general instructions for project management, including terminal commands, pack
> globs: *.*
> ---
> - Use PowerShell for terminal commands.
> - Before installing a new package, check if it's already installed:
> Get-ChildItem -Recurse -Filter package-name
> - If installed, upgrade using:
> expo upgrade <package-name>
> or


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.825629  
**Words**: ~140  
**Characters**: 1,041
