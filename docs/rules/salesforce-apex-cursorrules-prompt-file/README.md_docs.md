# Documentation: README.md

## File Metadata
- **Path**: `rules/salesforce-apex-cursorrules-prompt-file/README.md`
- **Size**: 1,155 bytes (1.13 KB)
- **Lines**: 23
- **Words**: 145
- **Extension**: .md
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
b9f52e3a80247d488bcef3198f9c97a976e3fb03f9d0d9f43271b66b94fd04fe
```

## Original Source

```md
# Salesforce Apex .cursorrules prompt file

**Author:** James Simone

This `.cursorrules` file configures Cursor AI to act as a senior full-stack Salesforce developer with expertise in Apex, design patterns (GoF, Null Object, Repository), and object-oriented programming.

The rules emphasize:

- **Testability:** Prioritizing code that is easy to test, leveraging existing patterns.
- **Simplicity & Readability:** Writing clear, concise, and maintainable code.
- **Performance:** Balancing performance with readability.
- **Reusability:** Creating reusable classes and methods.

Key technical guidelines include:

- Using `System.Queueable` with `System.Finalizer` for asynchronous operations (instead of `@future`).
- Preferring the Null Object pattern and polymorphism over nested conditionals.
- Adhering to specific variable naming conventions (e.g., `keyToValue` for Maps).
- Using `Enums` over string constants.
- Employing the Repository pattern for DML/SOQL unless the Selector pattern is already in use.
- Following specific class structure ("newspaper" rule) and commenting practices.
- Using `TODO:` comments to flag bugs or suboptimal code.

```



## High-Level Overview

This is a Markdown documentation file. It contains formatted text documentation for the project.

### Purpose
Provides human-readable documentation and information about the project.

### Key Sections
- Salesforce Apex .cursorrules prompt file


## Detailed Walkthrough

### File Analysis
- **Type**: MD file
- **Character count**: 1,155
- **Line count**: 23
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/salesforce-apex-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

This is a documentation file meant to be read by humans or rendered by Markdown viewers.
