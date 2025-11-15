# Documentation: drawscape-factorio-usage.mdc

## File Metadata

- **Path**: `rules/python-flask-json-guide-cursorrules-prompt-file/drawscape-factorio-usage.mdc`
- **Size**: 768 bytes
- **Lines**: 10
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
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

## Overview

This file `drawscape-factorio-usage.mdc` is located at `rules/python-flask-json-guide-cursorrules-prompt-file` in the repository.


## Content Analysis

- Total lines: 10
- Non-empty lines: 10
- Average line length: 75 chars

### Sample Content

> ---
> description: Specifies how to use the custom Drawscape Factorio Python module in Python files.
> globs: **/*.py
> ---
> - When working with Python files in this project, always utilize the custom Drawscape Factorio modul
> - Use the `createFactorio` and `importFUE5` functions from the `drawscape_factorio` module.
> - Ensure the following import statements are present: `from drawscape_factorio import create as crea
> - When using `importFUE5`, load the exported entities JSON file and pass the data to the function.
> - When calling `createFactorio`, provide the imported data and a configuration dictionary with `them
> - Write the resulting SVG string to an output file.


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.599386  
**Words**: ~108  
**Characters**: 768
