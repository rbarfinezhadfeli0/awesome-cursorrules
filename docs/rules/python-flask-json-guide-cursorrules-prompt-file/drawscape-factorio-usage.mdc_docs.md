# Documentation: drawscape-factorio-usage.mdc

## File Metadata
- **Path**: `rules/python-flask-json-guide-cursorrules-prompt-file/drawscape-factorio-usage.mdc`
- **Size**: 768 bytes (0.75 KB)
- **Lines**: 10
- **Words**: 100
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:48

## SHA256 Checksum
```
423b76b9b9496d604765ee7c3ff201ebe45fcf6a3e64dcd806bb2963498f1e87
```

## Original Source

```mdc
---
description: Specifies how to use the custom Drawscape Factorio Python module in Python files.
globs: **/*.py
---
- When working with Python files in this project, always utilize the custom Drawscape Factorio module.
- Use the `createFactorio` and `importFUE5` functions from the `drawscape_factorio` module.
- Ensure the following import statements are present: `from drawscape_factorio import create as createFactorio` and `from drawscape_factorio import importFUE5`.
- When using `importFUE5`, load the exported entities JSON file and pass the data to the function.
- When calling `createFactorio`, provide the imported data and a configuration dictionary with `theme_name`, `color_scheme`, and `show_layers`.
- Write the resulting SVG string to an output file.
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
- **Character count**: 768
- **Line count**: 10
- **Estimated reading time**: 0 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/python-flask-json-guide-cursorrules-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

