# Documentation: backend-communication-rules.mdc

## File Metadata

- **Path**: `rules/tauri-svelte-typescript-guide-cursorrules-prompt-f/backend-communication-rules.mdc`
- **Size**: 738 bytes
- **Lines**: 12
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `backend-communication-rules.mdc` is located at `rules/tauri-svelte-typescript-guide-cursorrules-prompt-f` in the repository.


## Content Analysis

- Total lines: 12
- Non-empty lines: 12
- Average line length: 60 chars

### Sample Content

> ---
> description: Rules for communicating with the external backend from the Tauri frontend.
> globs: src/lib/api/**/*.{ts,tsx}
> ---
> - Use Axios for HTTP requests from the Tauri frontend to the external backend.
> - Implement proper error handling for network requests and responses.
> - Use TypeScript interfaces to define the structure of data sent and received.
> - Consider implementing a simple API versioning strategy for future-proofing.
> - Handle potential CORS issues when communicating with the backend.
> - Ensure proper error handling for potential backend failures or slow responses.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:04.148109  
**Words**: ~104  
**Characters**: 738
