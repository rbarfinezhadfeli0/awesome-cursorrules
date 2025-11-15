# Documentation: vercel-ai-sdk-best-practices.mdc

## File Metadata

- **Path**: `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file/vercel-ai-sdk-best-practices.mdc`
- **Size**: 1,023 bytes
- **Lines**: 18
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Best practices for using the Vercel AI SDK in Next.js 15 applications with React Server Components and streaming capabilities.
globs: app/**/*
---
- Use `streamText` for streaming text responses from AI models.
- Use `streamObject` for streaming structured JSON responses.
- Implement proper error handling with `onFinish` callback.
- Use `onChunk` for real-time UI updates during streaming.
- Prefer server-side streaming for better performance and security.
- Use `smoothStream` for smoother streaming experiences.
- Implement proper loading states for AI responses.
- Use `useChat` for client-side chat interfaces when needed.
- Use `useCompletion` for client-side text completion interfaces.
- Handle rate limiting and quota management appropriately.
- Implement proper authentication and authorization for AI endpoints.
- Use environment variables for API keys and sensitive configuration.
- Cache AI responses when appropriate to reduce costs.
- Implement proper logging for debugging and monitoring.
```

## Overview

This file `vercel-ai-sdk-best-practices.mdc` is located at `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 18
- Non-empty lines: 18
- Average line length: 55 chars

### Sample Content

> ---
> description: Best practices for using the Vercel AI SDK in Next.js 15 applications with React Server
> globs: app/**/*
> ---
> - Use `streamText` for streaming text responses from AI models.
> - Use `streamObject` for streaming structured JSON responses.
> - Implement proper error handling with `onFinish` callback.
> - Use `onChunk` for real-time UI updates during streaming.
> - Prefer server-side streaming for better performance and security.
> - Use `smoothStream` for smoother streaming experiences.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.316902  
**Words**: ~144  
**Characters**: 1,023
