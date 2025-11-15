# Documentation: testing-guidelines.mdc

## File Metadata

- **Path**: `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file/testing-guidelines.mdc`
- **Size**: 1,852 bytes
- **Lines**: 28
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Testing guidelines for Next.js 15 and React 19 applications, including unit testing, integration testing, and end-to-end testing strategies.
globs: app/**/*
---
- Use Jest for unit testing React components and utility functions.
- Use React Testing Library for component testing with a focus on user behavior.
- Use Cypress or Playwright for end-to-end testing of user flows.
- Implement proper test coverage targets (aim for 80%+ coverage).
- Use mocking for external dependencies and API calls in unit tests.
- Test both success and error states for components and hooks.
- Use snapshot testing sparingly and only for simple, stable components.
- Implement proper test data setup and teardown with beforeEach/afterEach.
- Use describe blocks to group related tests for better organization.
- Test asynchronous behavior with proper async/await patterns.
- Use data-testid attributes for selecting elements in tests when necessary.
- Implement proper environment setup for different test types (unit, integration, e2e).
- Use factory functions for creating test data to reduce duplication.
- Test edge cases and boundary conditions for components and functions.
- Use page objects pattern for end-to-end tests to improve maintainability.
- Implement visual regression testing for critical UI components.
- Use code coverage tools to identify untested code paths.
- Test accessibility with tools like axe-core in Jest tests.
- Implement proper error boundary testing for React components.
- Use parameterized tests for testing multiple similar scenarios.
- Test responsive behavior with different viewport sizes.
- Implement proper cleanup between tests to prevent test interdependence.
- Use realistic data in tests rather than dummy data when possible.
- Test loading states, empty states, and error states for data-driven components.
```

## Overview

This file `testing-guidelines.mdc` is located at `rules/nextjs15-react19-vercelai-tailwind-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 28
- Non-empty lines: 28
- Average line length: 65 chars

### Sample Content

> ---
> description: Testing guidelines for Next.js 15 and React 19 applications, including unit testing, in
> globs: app/**/*
> ---
> - Use Jest for unit testing React components and utility functions.
> - Use React Testing Library for component testing with a focus on user behavior.
> - Use Cypress or Playwright for end-to-end testing of user flows.
> - Implement proper test coverage targets (aim for 80%+ coverage).
> - Use mocking for external dependencies and API calls in unit tests.
> - Test both success and error states for components and hooks.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.315461  
**Words**: ~277  
**Characters**: 1,852
