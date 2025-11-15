# Documentation: testing-guidelines.mdc

## File Metadata
- **Path**: `rules/angular-typescript-cursorrules-prompt-file/testing-guidelines.mdc`
- **Size**: 1,908 bytes (1.86 KB)
- **Lines**: 28
- **Words**: 267
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
09557a4841c42880e30c14e11211bfe2716aa4e321ccb921002c1fcf7497ff94
```

## Original Source

```mdc
---
description: Testing guidelines for Angular + TypeScript applications, including unit testing, component testing, and end-to-end testing strategies.
globs: src/**/*
---
- Use Jasmine and Karma for unit testing Angular components and services.
- Use Angular Testing Utilities for component testing with a focus on user behavior.
- Use Protractor or Cypress for end-to-end testing of user flows.
- Implement proper test coverage targets (aim for 80%+ coverage).
- Use mocking for external dependencies and HTTP calls in unit tests.
- Test both success and error states for components and services.
- Use snapshot testing sparingly and only for simple, stable components.
- Implement proper test data setup and teardown with beforeEach/afterEach.
- Use describe blocks to group related tests for better organization.
- Test asynchronous behavior with proper async/await patterns or Angular's async utilities.
- Use data-testid attributes for selecting elements in tests when necessary.
- Implement proper environment setup for different test types (unit, integration, e2e).
- Use factory functions for creating test data to reduce duplication.
- Test edge cases and boundary conditions for components and functions.
- Use page objects pattern for end-to-end tests to improve maintainability.
- Implement visual regression testing for critical UI components.
- Use code coverage tools to identify untested code paths.
- Test accessibility with tools like axe-core in Jasmine tests.
- Implement proper error handling testing for Angular components and services.
- Use parameterized tests for testing multiple similar scenarios.
- Test responsive behavior with different viewport sizes.
- Implement proper cleanup between tests to prevent test interdependence.
- Use realistic data in tests rather than dummy data when possible.
- Test loading states, empty states, and error states for data-driven components.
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
- **Character count**: 1,908
- **Line count**: 28
- **Estimated reading time**: 1 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/angular-typescript-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

