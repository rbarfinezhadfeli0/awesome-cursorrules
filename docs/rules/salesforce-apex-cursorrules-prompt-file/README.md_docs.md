# Documentation: README.md

## File Metadata

- **Path**: `rules/salesforce-apex-cursorrules-prompt-file/README.md`
- **Size**: 1,155 bytes
- **Lines**: 23
- **Type**: text/markdown
- **Language**: markdown

## Source Code

```markdown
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

## Overview

This file `README.md` is located at `rules/salesforce-apex-cursorrules-prompt-file` in the repository.


## Markdown Analysis

### Document Structure

- Salesforce Apex .cursorrules prompt file


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.906558  
**Words**: ~152  
**Characters**: 1,155
