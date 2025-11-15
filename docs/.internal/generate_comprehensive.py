#!/usr/bin/env python3
"""
Generate comprehensive_book.md and folder doc.md/sub.md files
"""

import os
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

def load_manifest():
    with open('docs/manifest.json', 'r') as f:
        return json.load(f)

def generate_folder_doc(folder_path, repo_root):
    """Generate doc.md for a folder with narrative context"""
    rel_path = folder_path.relative_to(repo_root) if folder_path != repo_root else Path('.')

    # Determine output location
    if rel_path == Path('.'):
        out_dir = Path('docs/root')
    else:
        out_dir = Path('docs') / rel_path

    if not out_dir.exists():
        out_dir.mkdir(parents=True, exist_ok=True)

    # Count files and subdirs
    files = list(folder_path.glob('*'))
    subdirs = [f for f in files if f.is_dir() and f.name not in {'.git', 'node_modules', '__pycache__', 'docs'}]
    text_files = [f for f in files if f.is_file()]

    doc = f"""# Folder Documentation: {folder_path.name or 'Root'}

## Overview

**Path**: `{rel_path}`
**Subdirectories**: {len(subdirs)}
**Files**: {len(text_files)}

## Purpose and Context

This folder {f'`{folder_path.name}`' if folder_path.name else 'is the repository root and'} contains the following structure:

"""

    if subdirs:
        doc += "### Subdirectories\n\n"
        for subdir in sorted(subdirs):
            doc += f"- **{subdir.name}/** - "
            # Try to infer purpose from name
            if 'test' in subdir.name.lower():
                doc += "Testing code and test files"
            elif 'doc' in subdir.name.lower():
                doc += "Documentation files"
            elif 'script' in subdir.name.lower():
                doc += "Utility scripts"
            elif 'src' in subdir.name.lower() or 'source' in subdir.name.lower():
                doc += "Source code"
            elif 'config' in subdir.name.lower():
                doc += "Configuration files"
            elif 'lib' in subdir.name.lower():
                doc += "Library code"
            elif 'bin' in subdir.name.lower():
                doc += "Binary executables or scripts"
            elif 'build' in subdir.name.lower() or 'dist' in subdir.name.lower():
                doc += "Build artifacts and distributions"
            else:
                doc += "Component of the project"
            doc += "\n"
        doc += "\n"

    if text_files:
        doc += "### Key Files\n\n"
        # Prioritize certain files
        priority_files = ['README.md', 'package.json', 'setup.py', 'Cargo.toml', 'go.mod', 'requirements.txt']
        shown_files = []

        for pf in priority_files:
            matches = [f for f in text_files if f.name == pf]
            if matches:
                shown_files.extend(matches)

        # Add remaining files (up to 20)
        remaining = [f for f in text_files if f not in shown_files]
        shown_files.extend(sorted(remaining)[:20])

        for file in shown_files:
            doc += f"- `{file.name}` - "
            # Infer purpose from extension
            ext = file.suffix.lower()
            if ext == '.md':
                doc += "Markdown documentation"
            elif ext in ['.py', '.js', '.ts', '.go', '.rs', '.java', '.cpp', '.c']:
                doc += f"Source code ({ext[1:].upper()})"
            elif ext in ['.json', '.yaml', '.yml', '.toml', '.ini', '.cfg']:
                doc += "Configuration file"
            elif ext in ['.txt', '.rst']:
                doc += "Text documentation"
            elif ext == '.sh':
                doc += "Shell script"
            else:
                doc += "Data file"
            doc += f" ([view](./{file.name}_docs.md))\n"

        if len(text_files) > len(shown_files):
            doc += f"\n_... and {len(text_files) - len(shown_files)} more files_\n"
        doc += "\n"

    doc += """
## Architecture and Design

This section provides architectural context for the components in this folder.

### Component Relationships

Files and modules in this folder interact with:
- Other folders in the repository (see index.md for navigation)
- External dependencies (see individual file documentation)

### Common Patterns

Review individual file documentation for specific patterns, implementations, and usage examples.

---

*This documentation was automatically generated.*
"""

    doc_path = out_dir / 'doc.md'
    doc_path.write_text(doc, encoding='utf-8')
    print(f"  Created {doc_path}")
    return doc_path

def generate_folder_sub(folder_path, repo_root):
    """Generate sub.md merging keywords from descendant files"""
    rel_path = folder_path.relative_to(repo_root) if folder_path != repo_root else Path('.')

    # Determine output location
    if rel_path == Path('.'):
        out_dir = Path('docs/root')
    else:
        out_dir = Path('docs') / rel_path

    if not out_dir.exists():
        return None

    # Collect all _kw.md files in this folder
    kw_files = list(out_dir.glob('*_kw.md'))

    if not kw_files:
        return None

    # Aggregate keywords
    all_keywords = defaultdict(list)

    for kw_file in kw_files:
        try:
            content = kw_file.read_text(encoding='utf-8')
            # Extract keywords from the file (simple pattern matching)
            import re
            keywords = re.findall(r'- \*\*([^*]+)\*\*', content)
            for kw in keywords:
                all_keywords[kw].append(kw_file.name)
        except:
            continue

    if not all_keywords:
        return None

    sub = f"""# Subfolder Keywords: {folder_path.name or 'Root'}

**Path**: `{rel_path}`
**Total Unique Keywords**: {len(all_keywords)}

## Aggregated Keywords A→Z

"""

    # Group by first letter
    grouped = defaultdict(list)
    for kw in all_keywords.keys():
        first_char = kw[0].upper() if kw else 'Other'
        grouped[first_char].append(kw)

    for char in sorted(grouped.keys()):
        sub += f"\n### {char}\n\n"
        for kw in sorted(grouped[char])[:200]:  # Limit per section
            sources = all_keywords[kw]
            sub += f"- **{kw}** - Found in {len(sources)} file(s)\n"

    sub += "\n---\n\n*Keywords aggregated from all files in this folder.*\n"

    sub_path = out_dir / 'sub.md'
    sub_path.write_text(sub, encoding='utf-8')
    print(f"  Created {sub_path}")
    return sub_path

def build_comprehensive_book(repo_root, manifest):
    """Build the comprehensive book from all documentation"""

    book = f"""# Comprehensive Repository Book

**Repository**: {manifest['repo_source']}
**Commit**: {manifest.get('commit_sha', 'unknown')}
**Generated**: {manifest['generated_at']}

This comprehensive book contains the complete narrative documentation for the entire repository, organized by folder.

---

## Table of Contents

"""

    # Build TOC
    docs_dir = Path('docs')
    folders = []
    for root, dirs, files in os.walk(docs_dir):
        root_path = Path(root)
        if '.internal' in str(root_path):
            continue
        if 'doc.md' in files:
            folders.append(root_path)

    for i, folder in enumerate(sorted(folders), 1):
        rel_path = folder.relative_to(docs_dir)
        folder_name = rel_path.name if rel_path.name != 'root' else 'Root'
        book += f"{i}. [{folder_name}](#{folder_name.lower().replace(' ', '-')})\n"

    book += "\n---\n\n"

    # Add each folder's documentation
    for folder in sorted(folders):
        rel_path = folder.relative_to(docs_dir)
        folder_name = rel_path.name if rel_path.name != 'root' else 'Root'

        book += f"\n# {folder_name}\n\n"

        # Include doc.md if it exists
        doc_path = folder / 'doc.md'
        if doc_path.exists():
            try:
                doc_content = doc_path.read_text(encoding='utf-8')
                # Remove the title (first line) to avoid duplication
                lines = doc_content.split('\n')
                if lines and lines[0].startswith('#'):
                    doc_content = '\n'.join(lines[1:])
                book += doc_content
                book += "\n\n---\n\n"
            except:
                pass

    # Add appendix with statistics
    book += f"""
# Appendix: Repository Statistics

## Documentation Metrics

- **Files Scanned**: {manifest['files_scanned']:,}
- **Documentation Files Created**: {manifest['docs_created']:,}
- **Total Words**: ~{manifest['words_estimated']:,}
- **Total Bytes**: {manifest['bytes_written']:,}

## File Distribution

"""

    # Count files by type
    file_types = defaultdict(int)
    for path, meta in manifest.get('file_map', {}).items():
        ext = Path(path).suffix.lower() or '.no-ext'
        file_types[ext] += 1

    book += "### By Extension\n\n"
    for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True)[:30]:
        book += f"- `{ext}`: {count:,} files\n"

    book += f"""

---

**End of Comprehensive Book**

*This book was automatically generated by the Repo Book Generator v{manifest['generator_version']}*
"""

    book_path = Path('docs/comprehensive_book.md')
    book_path.write_text(book, encoding='utf-8')
    print(f"\nCreated comprehensive book: {book_path}")
    print(f"Book size: {len(book):,} bytes, ~{len(book.split()):,} words")

    return book_path

def main():
    repo_root = Path('.')
    print("Generating folder doc.md and sub.md files...")

    # Find all folders
    folders = set()
    for root, dirs, files in os.walk(repo_root):
        root_path = Path(root)
        # Skip excluded directories
        if any(part in {'.git', 'node_modules', '__pycache__', 'docs'} for part in root_path.parts):
            continue
        folders.add(root_path)

    # Also add root
    folders.add(repo_root)

    print(f"Found {len(folders)} folders to process")

    created_docs = 0
    created_subs = 0

    for folder in sorted(folders):
        doc_path = generate_folder_doc(folder, repo_root)
        if doc_path:
            created_docs += 1

        sub_path = generate_folder_sub(folder, repo_root)
        if sub_path:
            created_subs += 1

    print(f"\nCreated {created_docs} doc.md files")
    print(f"Created {created_subs} sub.md files")

    # Load manifest and build comprehensive book
    print("\nBuilding comprehensive book...")
    manifest = load_manifest()
    book_path = build_comprehensive_book(repo_root, manifest)

    # Update manifest
    manifest['docs_created'] += created_docs + created_subs + 1  # +1 for comprehensive book
    with open('docs/manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"\nUpdated manifest: {manifest['docs_created']} total docs")
    print("\nDone!")

if __name__ == '__main__':
    main()
