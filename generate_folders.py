#!/usr/bin/env python3
"""
Phase 2: Generate Per-Folder Documentation
Creates index.md, doc.md, and sub.md for each directory
"""

import os
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime

REPO_ROOT = Path("/home/user/awesome-cursorrules")
DOCS_ROOT = REPO_ROOT / "docs"
PROGRESS_LOG = DOCS_ROOT / ".progress.log"

def log_progress(message):
    """Log progress"""
    timestamp = datetime.now().isoformat()
    log_msg = f"[{timestamp}] {message}\n"
    print(log_msg.strip())
    with open(PROGRESS_LOG, 'a', encoding='utf-8') as f:
        f.write(log_msg)

def get_folder_structure():
    """Get all directories in the repository"""
    folders = set()

    for root, dirs, files in os.walk(REPO_ROOT):
        # Skip excluded directories
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', 'docs', '__pycache__', '.venv']]

        rel_root = Path(root).relative_to(REPO_ROOT)
        folders.add(rel_root)

    return sorted(folders)

def generate_folder_index(folder_path, repo_rel_path):
    """Generate index.md for a folder"""
    docs_folder = DOCS_ROOT / repo_rel_path
    docs_folder.mkdir(parents=True, exist_ok=True)

    index_file = docs_folder / "index.md"

    # Get all files and subdirectories in this folder
    repo_folder = REPO_ROOT / repo_rel_path

    try:
        files = sorted([f for f in os.listdir(repo_folder) if os.path.isfile(repo_folder / f)])
        subdirs = sorted([d for d in os.listdir(repo_folder) if os.path.isdir(repo_folder / d)
                         and d not in ['.git', 'node_modules', 'docs', '__pycache__', '.venv']])
    except:
        files = []
        subdirs = []

    content = f"""# Index: {repo_rel_path if repo_rel_path != Path('.') else 'Root Directory'}

**Path**: `{repo_rel_path}/`

## Overview

This directory contains {len(files)} file(s) and {len(subdirs)} subdirectory(ies).

"""

    # Add subdirectories section
    if subdirs:
        content += "## Subdirectories\n\n"
        for subdir in subdirs:
            subdir_docs = f"{subdir}/index.md"
            content += f"- [`{subdir}/`](./{subdir_docs}) - {subdir} subdirectory\n"
        content += "\n"

    # Add files section
    if files:
        content += "## Files\n\n"
        for file in files:
            file_docs = f"{file}_docs.md"
            file_kw = f"{file}_kw.md"
            content += f"- **{file}**\n"
            content += f"  - [Documentation](./{file_docs})\n"
            content += f"  - [Keywords](./{file_kw})\n"
        content += "\n"

    # Add navigation links
    if repo_rel_path != Path('.'):
        parent_path = repo_rel_path.parent
        if parent_path == Path('.'):
            content += "## Navigation\n\n"
            content += "- [← Parent Directory](../index.md)\n"
            content += "- [📚 Comprehensive Book](../comprehensive_book.md)\n"
            content += "- [🔍 Global Keywords](../keywords.md)\n"
        else:
            parent_rel = os.path.relpath(parent_path, repo_rel_path)
            content += "## Navigation\n\n"
            content += f"- [← Parent Directory]({parent_rel}/index.md)\n"
            content += "- [📚 Comprehensive Book](../../comprehensive_book.md)\n"
            content += "- [🔍 Global Keywords](../../keywords.md)\n"
    else:
        content += "## Navigation\n\n"
        content += "- [📚 Comprehensive Book](./comprehensive_book.md)\n"
        content += "- [🔍 Global Keywords](./keywords.md)\n"

    content += f"""

---
*Generated: {datetime.now().isoformat()}*
"""

    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(content)

    return len(content)

def generate_folder_doc(folder_path, repo_rel_path):
    """Generate doc.md for a folder (narrative context)"""
    docs_folder = DOCS_ROOT / repo_rel_path
    docs_folder.mkdir(parents=True, exist_ok=True)

    doc_file = docs_folder / "doc.md"

    repo_folder = REPO_ROOT / repo_rel_path
    folder_name = repo_rel_path.name if repo_rel_path != Path('.') else 'awesome-cursorrules'

    content = f"""# Documentation: {folder_name}

**Path**: `{repo_rel_path}/`

## Purpose

"""

    # Determine folder purpose based on path
    path_str = str(repo_rel_path)

    if repo_rel_path == Path('.'):
        content += """This is the root directory of the awesome-cursorrules repository.

The repository is a curated collection of `.cursorrules` files for various technology stacks and frameworks. These rules help customize the Cursor AI code editor to follow specific coding standards, best practices, and conventions for different development environments.

### Repository Mission

To provide developers with high-quality, ready-to-use Cursor AI rules that enhance code generation quality and consistency across diverse technology stacks.
"""

    elif path_str.startswith('rules/'):
        folder_desc = folder_name.replace('-cursorrules-prompt-file', '').replace('-', ' ').title()
        content += f"""This directory contains Cursor AI rules for **{folder_desc}**.

### Technology Stack

The rules in this directory are specifically designed for projects using {folder_desc}.

### Files in This Directory

The directory typically contains:
- `.cursorrules` - Main cursor rules file
- `.mdc` files - Modular rule components that can be included
- `README.md` - Documentation about the rules

### Usage

These rules can be copied to your project's root directory to customize how Cursor AI generates code for {folder_desc} projects.
"""

    elif path_str == 'rules-new':
        content += """This directory contains newer, modular cursor rule definitions.

These rules are organized as individual `.mdc` (Markdown Component) files that can be composed together to create custom cursor rules configurations.
"""

    elif path_str == '.github':
        content += """This directory contains GitHub-specific configuration files.

### Contents
- Workflow definitions for GitHub Actions
- Funding configuration
- Issue and PR templates
"""

    elif path_str == '.github/workflows':
        content += """This directory contains GitHub Actions workflow definitions.

These YAML files define automated CI/CD pipelines that run when code is pushed or pull requests are created.
"""

    else:
        content += f"""This directory is part of the repository structure.

**Directory Name**: {folder_name}
**Full Path**: `{repo_rel_path}/`
"""

    # Add concepts section
    content += """

## Key Concepts

"""

    # Try to find README or .cursorrules to extract concepts
    readme_file = repo_folder / "README.md"
    cursorrules_file = repo_folder / ".cursorrules"

    concepts_found = False

    if readme_file.exists():
        try:
            with open(readme_file, 'r', encoding='utf-8') as f:
                readme_content = f.read()
                # Extract headers as concepts
                headers = re.findall(r'^##\s+(.+)$', readme_content, re.MULTILINE)
                if headers:
                    content += "Based on README.md:\n\n"
                    for header in headers[:10]:
                        content += f"- {header}\n"
                    concepts_found = True
        except:
            pass

    if not concepts_found and cursorrules_file.exists():
        try:
            with open(cursorrules_file, 'r', encoding='utf-8') as f:
                rules_content = f.read()
                headers = re.findall(r'^##\s+(.+)$', rules_content, re.MULTILINE)
                if headers:
                    content += "Based on .cursorrules file:\n\n"
                    for header in headers[:10]:
                        content += f"- {header}\n"
                    concepts_found = True
        except:
            pass

    if not concepts_found:
        content += "This directory organizes related files and subdirectories.\n"

    # Add flows/relationships
    content += """

## Related Directories

"""

    try:
        subdirs = [d for d in os.listdir(repo_folder) if os.path.isdir(repo_folder / d)
                  and d not in ['.git', 'node_modules', 'docs', '__pycache__', '.venv']]
        if subdirs:
            content += "This directory contains the following subdirectories:\n\n"
            for subdir in sorted(subdirs)[:20]:
                content += f"- [`{subdir}/`](./{subdir}/index.md)\n"
        else:
            content += "This directory contains no subdirectories.\n"
    except:
        content += "Directory structure information unavailable.\n"

    content += f"""

---
*Generated: {datetime.now().isoformat()}*
"""

    with open(doc_file, 'w', encoding='utf-8') as f:
        f.write(content)

    return len(content)

def generate_folder_sub(folder_path, repo_rel_path):
    """Generate sub.md for a folder (merged keywords from descendants)"""
    docs_folder = DOCS_ROOT / repo_rel_path
    docs_folder.mkdir(parents=True, exist_ok=True)

    sub_file = docs_folder / "sub.md"

    # Collect all keywords from _kw.md files in this directory
    all_keywords = defaultdict(list)

    kw_files = list(docs_folder.glob("*_kw.md"))

    for kw_file in kw_files:
        try:
            with open(kw_file, 'r', encoding='utf-8') as f:
                content = f.read()

                # Extract keywords from the file
                # Look for lines like "- **keyword**"
                keywords = re.findall(r'-\s+\*\*(\w+)\*\*', content)

                for kw in keywords:
                    first_letter = kw[0].upper() if kw else 'OTHER'
                    all_keywords[first_letter].append({
                        'keyword': kw,
                        'file': kw_file.stem.replace('_kw', '')
                    })
        except:
            continue

    content = f"""# Merged Keywords: {repo_rel_path if repo_rel_path != Path('.') else 'Root Directory'}

**Path**: `{repo_rel_path}/`

This file contains all keywords extracted from files in this directory.

**Total Unique Keywords**: {sum(len(set(kw['keyword'] for kw in kws)) for kws in all_keywords.values())}

## Keyword Index (A-Z)

"""

    if all_keywords:
        for letter in sorted(all_keywords.keys()):
            content += f"\n### {letter}\n\n"

            # Deduplicate keywords while preserving file references
            kw_dict = defaultdict(set)
            for item in all_keywords[letter]:
                kw_dict[item['keyword']].add(item['file'])

            for keyword in sorted(kw_dict.keys())[:100]:  # Limit per letter
                files = sorted(kw_dict[keyword])
                content += f"- **{keyword}** - Found in: "
                content += ", ".join(f"`{f}`" for f in files[:5])
                if len(files) > 5:
                    content += f" and {len(files)-5} more"
                content += "\n"
    else:
        content += "No keywords found in this directory.\n"

    content += f"""

---
*Generated: {datetime.now().isoformat()}*
"""

    with open(sub_file, 'w', encoding='utf-8') as f:
        f.write(content)

    return len(content)

def main():
    """Main execution for Phase 2"""
    print("="*80)
    print("PHASE 2: Per-Folder Documentation Generation")
    print("="*80)
    print()

    log_progress("Starting Phase 2: Per-folder documentation...")

    folders = get_folder_structure()
    log_progress(f"Found {len(folders)} directories to process")

    total_bytes = 0
    docs_created = 0

    for i, folder in enumerate(folders, 1):
        try:
            if i % 20 == 0:
                log_progress(f"Progress: {i}/{len(folders)} folders ({i*100//len(folders)}%)")

            # Generate three files for each folder
            bytes_written = 0
            bytes_written += generate_folder_index(folder, folder)
            bytes_written += generate_folder_doc(folder, folder)
            bytes_written += generate_folder_sub(folder, folder)

            total_bytes += bytes_written
            docs_created += 3

            log_progress(f"✓ Generated folder docs for: {folder}")

        except Exception as e:
            log_progress(f"ERROR processing folder {folder}: {str(e)}")

    print("\n" + "="*80)
    print("PHASE 2 COMPLETE: Per-Folder Documentation Generated")
    print("="*80)
    print(f"Folders processed: {len(folders)}")
    print(f"Docs created: {docs_created}")
    print(f"Bytes written: {total_bytes:,}")
    print()

if __name__ == "__main__":
    main()
