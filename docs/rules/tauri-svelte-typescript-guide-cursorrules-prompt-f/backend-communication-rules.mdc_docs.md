# Documentation: backend-communication-rules.mdc

## File Metadata
- **Path**: `rules/tauri-svelte-typescript-guide-cursorrules-prompt-f/backend-communication-rules.mdc`
- **Size**: 738 bytes (0.72 KB)
- **Lines**: 12
- **Words**: 100
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
1632878823b213e90aa7b4ffe55ffe92d585e4d9f94ac3fbe684eac48a306a89
```

## Original Source

```mdc
---
description: Rules for communicating with the external backend from the Tauri frontend.
globs: src/lib/api/**/*.{ts,tsx}
---
- Use Axios for HTTP requests from the Tauri frontend to the external backend.
- Implement proper error handling for network requests and responses.
- Use TypeScript interfaces to define the structure of data sent and received.
- Consider implementing a simple API versioning strategy for future-proofing.
- Handle potential CORS issues when communicating with the backend.
- Ensure proper error handling for potential backend failures or slow responses.
- Consider implementing retry mechanisms for failed requests.
- Use appropriate data serialization methods when sending/receiving complex data structures.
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
- **Character count**: 738
- **Line count**: 12
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/tauri-svelte-typescript-guide-cursorrules-prompt-f/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

