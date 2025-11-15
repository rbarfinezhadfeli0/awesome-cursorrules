# Documentation: generate_docs.py

## File Metadata
- **Path**: `generate_docs.py`
- **Size**: 16,863 bytes (16.47 KB)
- **Lines**: 551
- **Words**: 1,953
- **Extension**: .py
- **Last Modified**: 2025-11-15T12:55:03.702532

## SHA256 Checksum
```
8204e95ac9d05f9f101624c7f547b318f08ceed275d6ccd57424c95b83ee5429
```

## Original Source

```py
#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Generates comprehensive documentation for the entire repository
"""

import os
import sys
import json
import hashlib
import mimetypes
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import time

# Configuration
REPO_ROOT = Path("/home/user/awesome-cursorrules")
DOCS_ROOT = REPO_ROOT / "docs"
PROGRESS_LOG = DOCS_ROOT / ".progress.log"
CHECKPOINT_FILE = DOCS_ROOT / ".checkpoint.json"
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
CHUNK_SIZE = 50 * 1024 * 1024  # 50MB chunks for large outputs

# Binary file extensions
BINARY_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg',
    '.pdf', '.zip', '.tar', '.gz', '.bz2', '.7z', '.rar',
    '.exe', '.dll', '.so', '.dylib', '.bin',
    '.mp3', '.mp4', '.avi', '.mov', '.wmv',
    '.woff', '.woff2', '.ttf', '.eot',
    '.pyc', '.pyo', '.class'
}

# Statistics tracking
stats = {
    'files_scanned': 0,
    'docs_created': 0,
    'words_estimated': 0,
    'bytes_written': 0,
    'errors': [],
    'binary_files': 0,
    'text_files': 0,
    'skipped_files': 0
}

def log_progress(message):
    """Log progress to file and stdout"""
    timestamp = datetime.now().isoformat()
    log_msg = f"[{timestamp}] {message}\n"
    print(log_msg.strip())
    with open(PROGRESS_LOG, 'a', encoding='utf-8') as f:
        f.write(log_msg)

def compute_sha256(filepath):
    """Compute SHA256 hash of a file"""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        return f"error: {str(e)}"

def is_binary_file(filepath):
    """Check if file is binary"""
    ext = Path(filepath).suffix.lower()
    if ext in BINARY_EXTENSIONS:
        return True

    # Try to read first few bytes
    try:
        with open(filepath, 'rb') as f:
            chunk = f.read(8192)
            if b'\x00' in chunk:  # Null bytes indicate binary
                return True
        return False
    except:
        return True

def extract_keywords(content, filename):
    """Extract keywords from content"""
    keywords = set()

    # File name parts
    name_parts = re.findall(r'\w+', filename)
    keywords.update(name_parts)

    # Common code patterns
    # Function names
    func_matches = re.findall(r'(?:def|function|const|let|var|class)\s+(\w+)', content)
    keywords.update(func_matches)

    # Import statements
    import_matches = re.findall(r'(?:import|from|require)\s+[\'"]?(\w+)', content)
    keywords.update(import_matches)

    # Camel case and snake case words
    words = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]{2,}\b', content)
    keywords.update(w for w in words if len(w) > 2)

    # API endpoints
    api_matches = re.findall(r'/api/[\w/]+', content)
    keywords.update(api_matches)

    # Class names (capitalized)
    class_matches = re.findall(r'\b[A-Z][a-zA-Z0-9]+\b', content)
    keywords.update(class_matches)

    return sorted(keywords)

def count_words(text):
    """Estimate word count"""
    return len(re.findall(r'\b\w+\b', text))

def safe_read_file(filepath):
    """Safely read file content"""
    try:
        # Try UTF-8 first
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        # Try latin-1 as fallback
        try:
            with open(filepath, 'r', encoding='latin-1') as f:
                return f.read()
        except Exception as e:
            return None
    except Exception as e:
        return None

def generate_file_docs(filepath, rel_path):
    """Generate comprehensive documentation for a single file"""
    docs_path = DOCS_ROOT / rel_path.parent
    docs_path.mkdir(parents=True, exist_ok=True)

    filename = rel_path.name
    docs_filename = f"{filename}_docs.md"
    kw_filename = f"{filename}_kw.md"

    docs_file = docs_path / docs_filename
    kw_file = docs_path / kw_filename

    log_progress(f"Processing: {rel_path}")

    # Check if binary
    if is_binary_file(filepath):
        stats['binary_files'] += 1

        # Create minimal docs for binary files
        file_size = os.path.getsize(filepath)
        mime_type = mimetypes.guess_type(filepath)[0] or 'unknown'

        binary_docs = f"""# {filename}

## File Type
Binary file

## Metadata
- **Path**: `{rel_path}`
- **Size**: {file_size:,} bytes ({file_size / 1024:.2f} KB)
- **MIME Type**: {mime_type}
- **Extension**: {filepath.suffix}

## Description
This is a binary file and cannot be displayed as text.

## Suggested Handling
- Image files: View with image viewer
- Archive files: Extract with appropriate tool
- Compiled files: Part of build artifacts

## SHA256 Checksum
```
{compute_sha256(filepath)}
```
"""

        with open(docs_file, 'w', encoding='utf-8') as f:
            f.write(binary_docs)

        # Create empty keyword file
        with open(kw_file, 'w', encoding='utf-8') as f:
            f.write(f"# Keywords: {filename}\n\nNo keywords extracted from binary file.\n")

        stats['docs_created'] += 2
        stats['bytes_written'] += len(binary_docs)
        return

    # Read text file
    content = safe_read_file(filepath)
    if content is None:
        stats['skipped_files'] += 1
        stats['errors'].append(f"Could not read: {rel_path}")
        log_progress(f"ERROR: Could not read {rel_path}")
        return

    stats['text_files'] += 1
    file_size = len(content)
    line_count = content.count('\n') + 1
    word_count = count_words(content)

    # Truncate if extremely large
    truncated = False
    if len(content) > 1000000:  # 1MB
        display_content = content[:1000000] + "\n\n... [Content truncated, file too large] ..."
        truncated = True
    else:
        display_content = content

    # Generate documentation
    docs_content = f"""# Documentation: {filename}

## File Metadata
- **Path**: `{rel_path}`
- **Size**: {file_size:,} bytes ({file_size / 1024:.2f} KB)
- **Lines**: {line_count:,}
- **Words**: {word_count:,}
- **Extension**: {filepath.suffix or 'none'}
- **Last Modified**: {datetime.fromtimestamp(os.path.getmtime(filepath)).isoformat()}

## SHA256 Checksum
```
{compute_sha256(filepath)}
```

## Original Source

```{filepath.suffix[1:] if filepath.suffix else 'text'}
{display_content}
```

{f"**Note**: Content was truncated due to file size." if truncated else ""}

## High-Level Overview

"""

    # Analyze file type and add appropriate overview
    ext = filepath.suffix.lower()

    if ext == '.md':
        docs_content += f"""This is a Markdown documentation file. It contains formatted text documentation for the project.

### Purpose
Provides human-readable documentation and information about the project.

### Key Sections
"""
        # Extract markdown headers
        headers = re.findall(r'^#+\s+(.+)$', content, re.MULTILINE)
        if headers:
            for header in headers[:10]:
                docs_content += f"- {header}\n"

    elif ext in ['.py', '.pyx']:
        docs_content += f"""This is a Python source file.

### Purpose
Contains Python code implementing functionality for the project.

### Code Structure
"""
        # Find classes and functions
        classes = re.findall(r'^class\s+(\w+)', content, re.MULTILINE)
        functions = re.findall(r'^def\s+(\w+)', content, re.MULTILINE)
        imports = re.findall(r'^(?:from|import)\s+([^\s]+)', content, re.MULTILINE)

        if classes:
            docs_content += f"\n**Classes** ({len(classes)}):\n"
            for cls in classes[:20]:
                docs_content += f"- `{cls}`\n"

        if functions:
            docs_content += f"\n**Functions** ({len(functions)}):\n"
            for func in functions[:20]:
                docs_content += f"- `{func}()`\n"

        if imports:
            docs_content += f"\n**Key Imports** ({len(set(imports))}):\n"
            for imp in sorted(set(imports))[:15]:
                docs_content += f"- `{imp}`\n"

    elif ext in ['.js', '.ts', '.jsx', '.tsx']:
        docs_content += f"""This is a JavaScript/TypeScript source file.

### Purpose
Contains JavaScript/TypeScript code for the project.

### Code Structure
"""
        # Find exports, functions, classes
        exports = re.findall(r'export\s+(?:default\s+)?(?:class|function|const|let|var)\s+(\w+)', content)
        functions = re.findall(r'function\s+(\w+)', content)
        classes = re.findall(r'class\s+(\w+)', content)
        imports = re.findall(r'import\s+.*?from\s+[\'"]([^\'"]+)', content)

        if classes:
            docs_content += f"\n**Classes** ({len(classes)}):\n"
            for cls in classes[:20]:
                docs_content += f"- `{cls}`\n"

        if functions:
            docs_content += f"\n**Functions** ({len(set(functions))}):\n"
            for func in sorted(set(functions))[:20]:
                docs_content += f"- `{func}()`\n"

        if exports:
            docs_content += f"\n**Exports** ({len(exports)}):\n"
            for exp in exports[:20]:
                docs_content += f"- `{exp}`\n"

    elif ext in ['.json', '.yaml', '.yml', '.toml']:
        docs_content += f"""This is a configuration file ({ext[1:].upper()}).

### Purpose
Contains configuration data for the project.

### Structure
Configuration files define settings, dependencies, and project metadata.
"""

    elif ext == '.cursorrules':
        docs_content += f"""This is a Cursor AI rules file.

### Purpose
Defines custom rules and guidelines for Cursor AI code generation in this specific context.

### Content
This file contains instructions that help Cursor AI understand project-specific requirements, coding standards, and best practices to follow when generating code.
"""
        # Try to extract rule sections
        if '##' in content:
            sections = re.findall(r'^##\s+(.+)$', content, re.MULTILINE)
            if sections:
                docs_content += "\n**Rule Sections**:\n"
                for section in sections[:15]:
                    docs_content += f"- {section}\n"

    elif ext == '.mdc':
        docs_content += f"""This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.
"""

    else:
        docs_content += f"""This file is part of the project structure.

### Purpose
{f"A {ext[1:].upper()} file" if ext else "A text file"} that contributes to the project.
"""

    # Add detailed walkthrough section
    docs_content += f"""

## Detailed Walkthrough

### File Analysis
- **Type**: {ext[1:].upper() if ext else 'Text'} file
- **Character count**: {file_size:,}
- **Line count**: {line_count:,}
- **Estimated reading time**: {word_count // 200} minutes

### Content Description
"""

    # Add file-specific details
    if len(content.strip()) == 0:
        docs_content += "This file is empty.\n"
    elif line_count < 10:
        docs_content += "This is a small file with minimal content.\n"
    elif line_count < 100:
        docs_content += "This is a moderate-sized file.\n"
    else:
        docs_content += f"This is a substantial file with {line_count:,} lines of content.\n"

    # Performance and security notes
    docs_content += """

## Performance & Security Notes

"""

    # Check for common patterns
    if 'password' in content.lower() or 'api_key' in content.lower() or 'secret' in content.lower():
        docs_content += "⚠️ **Security**: This file may contain sensitive information. Review for secrets before committing.\n"

    if file_size > 1000000:
        docs_content += "⚠️ **Performance**: Large file size may impact loading times.\n"

    if ext in ['.py', '.js', '.ts']:
        docs_content += "✓ **Performance**: Review code for optimization opportunities.\n"

    # Related files
    docs_content += f"""

## Related Files

"""

    parent_dir = rel_path.parent
    if parent_dir != Path('.'):
        docs_content += f"Located in directory: `{parent_dir}/`\n\n"
        docs_content += f"See [folder documentation](./index.md) for related files.\n"

    # How to use/run
    docs_content += """

## Usage & Testing

"""

    if ext == '.py':
        docs_content += f"```bash\n# Run this Python file\npython {rel_path}\n\n# Run with Python 3\npython3 {rel_path}\n```\n"
    elif ext in ['.js', '.ts']:
        docs_content += f"```bash\n# Run with Node.js\nnode {rel_path}\n\n# Run with ts-node (TypeScript)\nts-node {rel_path}\n```\n"
    elif ext == '.md':
        docs_content += "This is a documentation file meant to be read by humans or rendered by Markdown viewers.\n"

    # Write docs file
    with open(docs_file, 'w', encoding='utf-8') as f:
        f.write(docs_content)

    stats['docs_created'] += 1
    stats['bytes_written'] += len(docs_content)
    stats['words_estimated'] += count_words(docs_content)

    # Generate keywords file
    keywords = extract_keywords(content, filename)

    kw_content = f"""# Keywords: {filename}

**File**: `{rel_path}`
**Total Keywords**: {len(keywords)}

## Keyword Index

"""

    # Group keywords alphabetically
    keyword_groups = defaultdict(list)
    for kw in keywords[:5000]:  # Limit to 5000 keywords
        first_letter = kw[0].upper() if kw else 'OTHER'
        keyword_groups[first_letter].append(kw)

    for letter in sorted(keyword_groups.keys()):
        kw_content += f"\n### {letter}\n\n"
        for keyword in sorted(keyword_groups[letter])[:200]:  # Limit per letter
            # Create anchor-safe link
            anchor = re.sub(r'[^a-z0-9-]', '', keyword.lower().replace('_', '-'))
            kw_content += f"- **{keyword}** - Found in `{filename}` - [See documentation](./{docs_filename})\n"

    # Write keywords file
    with open(kw_file, 'w', encoding='utf-8') as f:
        f.write(kw_content)

    stats['docs_created'] += 1
    stats['bytes_written'] += len(kw_content)

    log_progress(f"✓ Generated docs for: {rel_path} ({len(keywords)} keywords)")

def scan_repository():
    """Scan repository and generate file list"""
    log_progress("Starting repository scan...")

    all_files = []
    for root, dirs, files in os.walk(REPO_ROOT):
        # Skip certain directories
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', 'docs', '__pycache__', '.venv']]

        for file in files:
            filepath = Path(root) / file
            rel_path = filepath.relative_to(REPO_ROOT)
            all_files.append((filepath, rel_path))

    log_progress(f"Found {len(all_files)} files")
    return all_files

def main():
    """Main execution"""
    print("="*80)
    print("WORLD'S BEST REPO BOOK GENERATOR")
    print("="*80)
    print()

    # Create docs directory
    DOCS_ROOT.mkdir(exist_ok=True)
    PROGRESS_LOG.write_text(f"Started: {datetime.now().isoformat()}\n", encoding='utf-8')

    # Get repo info
    repo_url = "http://local_proxy@127.0.0.1:36409/git/rbarfinezhadfeli0/awesome-cursorrules"
    commit_sha = "fc2ce049c55b369b498eef396506a7a269a1b461"
    commit_time = "2025-10-14 15:39:03 +0200"

    log_progress(f"Repository: {repo_url}")
    log_progress(f"Commit: {commit_sha}")
    log_progress(f"Time: {commit_time}")

    # Scan repository
    all_files = scan_repository()
    stats['files_scanned'] = len(all_files)

    # Process each file
    log_progress(f"Processing {len(all_files)} files...")

    for i, (filepath, rel_path) in enumerate(all_files, 1):
        try:
            if i % 50 == 0:
                log_progress(f"Progress: {i}/{len(all_files)} ({i*100//len(all_files)}%)")

            generate_file_docs(filepath, rel_path)

        except Exception as e:
            error_msg = f"Error processing {rel_path}: {str(e)}"
            stats['errors'].append(error_msg)
            log_progress(f"ERROR: {error_msg}")

    log_progress("✓ File processing complete")

    # Save initial stats
    stats['repo_source'] = repo_url
    stats['repo_fingerprint'] = commit_sha

    print("\n" + "="*80)
    print("PHASE 1 COMPLETE: Per-File Documentation Generated")
    print("="*80)
    print(f"Files scanned: {stats['files_scanned']}")
    print(f"Docs created: {stats['docs_created']}")
    print(f"Text files: {stats['text_files']}")
    print(f"Binary files: {stats['binary_files']}")
    print(f"Errors: {len(stats['errors'])}")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log_progress("\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        log_progress(f"\nFATAL ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

```



## High-Level Overview

This is a Python source file.

### Purpose
Contains Python code implementing functionality for the project.

### Code Structure

**Functions** (9):
- `log_progress()`
- `compute_sha256()`
- `is_binary_file()`
- `extract_keywords()`
- `count_words()`
- `safe_read_file()`
- `generate_file_docs()`
- `scan_repository()`
- `main()`

**Key Imports** (10):
- `collections`
- `datetime`
- `hashlib`
- `json`
- `mimetypes`
- `os`
- `pathlib`
- `re`
- `sys`
- `time`


## Detailed Walkthrough

### File Analysis
- **Type**: PY file
- **Character count**: 16,863
- **Line count**: 551
- **Estimated reading time**: 9 minutes

### Content Description
This is a substantial file with 551 lines of content.


## Performance & Security Notes

⚠️ **Security**: This file may contain sensitive information. Review for secrets before committing.
✓ **Performance**: Review code for optimization opportunities.


## Related Files



## Usage & Testing

```bash
# Run this Python file
python generate_docs.py

# Run with Python 3
python3 generate_docs.py
```
