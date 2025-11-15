# Documentation: python-general-rules.mdc

## File Metadata

- **Path**: `rules/python-cursorrules-prompt-file-best-practices/python-general-rules.mdc`
- **Size**: 1,357 bytes
- **Lines**: 19
- **Type**: application/vnd.marlin.drm.mdcf
- **Language**: unknown

## Source Code

```
---
description: Applies general Python development guidelines including typing, docstrings, dependency management, testing with pytest, and code style using Ruff.
globs: **/*.py
---
- For any python file, be sure to ALWAYS add typing annotations to each function or class. Be sure to include return types when necessary.
- Add descriptive docstrings to all python functions and classes as well. Please use pep257 convention. Update existing docstrings if need be.
- Make sure you keep any comments that exist in a file.
- When writing tests, make sure that you ONLY use pytest or pytest plugins, do NOT use the unittest module.
- All tests should have typing annotations as well.
- All tests should be in ./tests. Be sure to create all necessary files and folders. If you are creating files inside of ./tests or ./src/goob_ai, be sure to make a init.py file if one does not exist.
- All tests should be fully annotated and should contain docstrings.
- Be sure to import the following if TYPE_CHECKING:
  from _pytest.capture import CaptureFixture
  from _pytest.fixtures import FixtureRequest
  from _pytest.logging import LogCaptureFixture
  from _pytest.monkeypatch import MonkeyPatch
  from pytest_mock.plugin import MockerFixture
- Dependency management via https://github.com/astral-sh/uv and virtual environments.
- Code style consistency using Ruff.
```

## Overview

This file `python-general-rules.mdc` is located at `rules/python-cursorrules-prompt-file-best-practices` in the repository.


## Content Analysis

- Total lines: 19
- Non-empty lines: 19
- Average line length: 70 chars

### Sample Content

> ---
> description: Applies general Python development guidelines including typing, docstrings, dependency 
> globs: **/*.py
> ---
> - For any python file, be sure to ALWAYS add typing annotations to each function or class. Be sure t
> - Add descriptive docstrings to all python functions and classes as well. Please use pep257 conventi
> - Make sure you keep any comments that exist in a file.
> - When writing tests, make sure that you ONLY use pytest or pytest plugins, do NOT use the unittest 
> - All tests should have typing annotations as well.
> - All tests should be in ./tests. Be sure to create all necessary files and folders. If you are crea


## Related Files

_(Links will be populated during verification phase)_


---

**Generated**: 2025-11-15T08:55:03.519791  
**Words**: ~203  
**Characters**: 1,357
