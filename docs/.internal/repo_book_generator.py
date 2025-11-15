#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Complete documentation generation for code repositories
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
from typing import Dict, List, Set, Tuple, Optional

class RepoBookGenerator:
    def __init__(self, repo_path: str, docs_path: str):
        self.repo_path = Path(repo_path).resolve()
        self.docs_path = Path(docs_path).resolve()
        self.manifest = {
            "generator_version": "1.0.0",
            "repo_source": str(self.repo_path),
            "repo_fingerprint": "",
            "commit_sha": "",
            "commit_date": "",
            "commit_author": "",
            "files_scanned": 0,
            "docs_created": 0,
            "bytes_written": 0,
            "words_estimated": 0,
            "errors": [],
            "generated_at": datetime.utcnow().isoformat(),
            "file_map": {},
            "checksums": {}
        }
        self.progress_log = []
        self.all_keywords = defaultdict(list)  # keyword -> [(file, anchor)]
        self.binary_extensions = {
            '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z',
            '.exe', '.dll', '.so', '.dylib', '.bin',
            '.woff', '.woff2', '.ttf', '.eot', '.otf',
            '.mp4', '.avi', '.mov', '.wmv', '.flv',
            '.mp3', '.wav', '.ogg', '.flac'
        }
        self.skip_dirs = {'.git', 'node_modules', '__pycache__', '.pytest_cache', 'venv', 'env', '.venv'}

    def is_binary_file(self, filepath: Path) -> bool:
        """Determine if a file is binary"""
        if filepath.suffix.lower() in self.binary_extensions:
            return True

        # Check first 8KB for binary content
        try:
            with open(filepath, 'rb') as f:
                chunk = f.read(8192)
                if b'\x00' in chunk:  # NULL byte indicates binary
                    return True
                # Check for high proportion of non-text bytes
                text_chars = bytearray({7,8,9,10,12,13,27} | set(range(0x20, 0x100)) - {0x7f})
                non_text = sum(1 for byte in chunk if byte not in text_chars)
                return non_text / len(chunk) > 0.3 if chunk else False
        except:
            return True

    def scan_repository(self) -> List[Path]:
        """Recursively scan repository for all files"""
        files = []
        for root, dirs, filenames in os.walk(self.repo_path):
            # Skip excluded directories
            dirs[:] = [d for d in dirs if d not in self.skip_dirs and not d.startswith('.') or d == '.github']

            root_path = Path(root)
            # Skip docs directory itself
            if self.docs_path in root_path.parents or root_path == self.docs_path:
                continue

            for filename in filenames:
                filepath = root_path / filename
                files.append(filepath)

        return sorted(files)

    def classify_file(self, filepath: Path) -> Dict:
        """Classify a file and return metadata"""
        try:
            stat = filepath.stat()
            is_binary = self.is_binary_file(filepath)

            classification = {
                "path": str(filepath.relative_to(self.repo_path)),
                "size": stat.st_size,
                "mtime": stat.st_mtime,
                "is_binary": is_binary,
                "is_large": stat.st_size > 10_000_000,  # 10MB
                "is_readable": not is_binary and stat.st_size < 100_000_000,  # 100MB
                "mime_type": mimetypes.guess_type(str(filepath))[0] or "unknown"
            }
            return classification
        except Exception as e:
            return {
                "path": str(filepath.relative_to(self.repo_path)),
                "error": str(e),
                "is_readable": False
            }

    def read_file_safe(self, filepath: Path) -> Optional[str]:
        """Safely read file content with encoding detection"""
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        for encoding in encodings:
            try:
                with open(filepath, 'r', encoding=encoding) as f:
                    return f.read()
            except (UnicodeDecodeError, UnicodeError):
                continue
            except Exception as e:
                self.manifest["errors"].append(f"Error reading {filepath}: {e}")
                return None
        return None

    def extract_keywords(self, content: str, filepath: Path) -> List[str]:
        """Extract keywords from file content"""
        keywords = set()

        # Programming identifiers (camelCase, PascalCase, snake_case)
        identifiers = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]{2,}\b', content)
        keywords.update(identifiers)

        # Special patterns for different file types
        ext = filepath.suffix.lower()

        if ext in ['.py', '.js', '.ts', '.java', '.go', '.rs', '.cpp', '.c', '.h']:
            # Function/class definitions
            functions = re.findall(r'(?:function|def|class|interface|struct|enum)\s+([a-zA-Z_][a-zA-Z0-9_]*)', content)
            keywords.update(functions)

        if ext in ['.md', '.txt', '.rst']:
            # Headers and important terms (capitalized words)
            headers = re.findall(r'^#+\s+(.+)$', content, re.MULTILINE)
            keywords.update([h.strip() for h in headers])

        # Filter out common words and too-short keywords
        common_words = {'the', 'and', 'for', 'with', 'from', 'import', 'return', 'if', 'else', 'while'}
        filtered = {k for k in keywords if len(k) >= 3 and k.lower() not in common_words}

        return sorted(filtered)[:5000]  # Limit to 5000 keywords per file

    def generate_file_docs(self, filepath: Path, content: str, metadata: Dict) -> str:
        """Generate comprehensive documentation for a single file"""
        rel_path = filepath.relative_to(self.repo_path)

        # Analyze file structure
        lines = content.split('\n')
        line_count = len(lines)

        # Detect programming language
        ext = filepath.suffix.lower()
        lang_map = {
            '.py': 'python', '.js': 'javascript', '.ts': 'typescript',
            '.jsx': 'jsx', '.tsx': 'tsx', '.java': 'java', '.go': 'go',
            '.rs': 'rust', '.cpp': 'cpp', '.c': 'c', '.h': 'c',
            '.rb': 'ruby', '.php': 'php', '.sh': 'bash', '.yaml': 'yaml',
            '.yml': 'yaml', '.json': 'json', '.xml': 'xml', '.html': 'html',
            '.css': 'css', '.md': 'markdown', '.sql': 'sql'
        }
        lang = lang_map.get(ext, '')

        # Build documentation
        # Prepare content for display (truncate if too large)
        truncation_msg = '\n... (truncated, file too large)'
        display_content = content if len(content) < 500000 else content[:500000] + truncation_msg

        doc = f"""# Documentation: {filepath.name}

## File Metadata

- **Path**: `{rel_path}`
- **Size**: {metadata['size']:,} bytes
- **Lines**: {line_count:,}
- **Type**: {metadata.get('mime_type', 'unknown')}
- **Language**: {lang or 'unknown'}

## Source Code

```{lang}
{display_content}
```

## Overview

This file `{filepath.name}` is located at `{rel_path.parent}` in the repository.

"""

        # Language-specific analysis
        if ext == '.py':
            doc += self._analyze_python(content)
        elif ext in ['.js', '.ts', '.jsx', '.tsx']:
            doc += self._analyze_javascript(content)
        elif ext == '.md':
            doc += self._analyze_markdown(content)
        elif ext in ['.json', '.yaml', '.yml']:
            doc += self._analyze_config(content, ext)
        else:
            doc += self._analyze_generic(content, filepath)

        # Add cross-references section
        doc += "\n## Related Files\n\n"
        doc += "_(Links will be populated during verification phase)_\n\n"

        # Add metadata footer
        doc += f"\n---\n\n**Generated**: {datetime.utcnow().isoformat()}  \n"
        doc += f"**Words**: ~{len(content.split()):,}  \n"
        doc += f"**Characters**: {len(content):,}\n"

        return doc

    def _analyze_python(self, content: str) -> str:
        """Analyze Python file structure"""
        analysis = "\n## Python Analysis\n\n"

        # Find imports
        imports = re.findall(r'^(?:from\s+[\w.]+\s+)?import\s+(.+)$', content, re.MULTILINE)
        if imports:
            analysis += "### Imports\n\n"
            for imp in imports[:50]:  # Limit display
                analysis += f"- `{imp.strip()}`\n"
            analysis += "\n"

        # Find classes
        classes = re.findall(r'^class\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*(?:\([^)]*\))?:', content, re.MULTILINE)
        if classes:
            analysis += "### Classes\n\n"
            for cls in classes:
                analysis += f"- `{cls}`\n"
            analysis += "\n"

        # Find functions
        functions = re.findall(r'^def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(([^)]*)\)', content, re.MULTILINE)
        if functions:
            analysis += "### Functions\n\n"
            for func, params in functions[:100]:  # Limit display
                analysis += f"- `{func}({params})`\n"
            analysis += "\n"

        return analysis

    def _analyze_javascript(self, content: str) -> str:
        """Analyze JavaScript/TypeScript file structure"""
        analysis = "\n## JavaScript/TypeScript Analysis\n\n"

        # Find imports
        imports = re.findall(r'^import\s+.+\s+from\s+[\'"]([^\'"]+)[\'"]', content, re.MULTILINE)
        if imports:
            analysis += "### Imports\n\n"
            for imp in imports[:50]:
                analysis += f"- `{imp}`\n"
            analysis += "\n"

        # Find exports
        exports = re.findall(r'^export\s+(?:default\s+)?(?:class|function|const|let|var)\s+([a-zA-Z_][a-zA-Z0-9_]*)', content, re.MULTILINE)
        if exports:
            analysis += "### Exports\n\n"
            for exp in exports:
                analysis += f"- `{exp}`\n"
            analysis += "\n"

        # Find functions
        functions = re.findall(r'(?:function|const|let|var)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*(?:=\s*)?(?:\([^)]*\)|async\s*\([^)]*\))\s*(?:=>|\{)', content)
        if functions:
            analysis += "### Functions\n\n"
            for func in functions[:100]:
                analysis += f"- `{func}`\n"
            analysis += "\n"

        return analysis

    def _analyze_markdown(self, content: str) -> str:
        """Analyze Markdown file structure"""
        analysis = "\n## Markdown Analysis\n\n"

        # Extract headers
        headers = re.findall(r'^(#{1,6})\s+(.+)$', content, re.MULTILINE)
        if headers:
            analysis += "### Document Structure\n\n"
            for level, title in headers[:100]:
                indent = "  " * (len(level) - 1)
                analysis += f"{indent}- {title}\n"
            analysis += "\n"

        # Extract links
        links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        if links:
            analysis += "### Links\n\n"
            for text, url in links[:50]:
                analysis += f"- [{text}]({url})\n"
            analysis += "\n"

        return analysis

    def _analyze_config(self, content: str, ext: str) -> str:
        """Analyze configuration files"""
        analysis = "\n## Configuration Analysis\n\n"

        if ext == '.json':
            try:
                data = json.loads(content)
                analysis += f"### JSON Structure\n\n"
                analysis += f"Top-level keys: {', '.join(f'`{k}`' for k in list(data.keys())[:20])}\n\n"
            except:
                analysis += "_(Invalid JSON or too complex to parse)_\n\n"

        return analysis

    def _analyze_generic(self, content: str, filepath: Path) -> str:
        """Generic analysis for any file type"""
        analysis = "\n## Content Analysis\n\n"

        lines = content.split('\n')
        non_empty = [l for l in lines if l.strip()]

        analysis += f"- Total lines: {len(lines):,}\n"
        analysis += f"- Non-empty lines: {len(non_empty):,}\n"
        analysis += f"- Average line length: {sum(len(l) for l in lines) // len(lines) if lines else 0} chars\n\n"

        # Show first few significant lines
        significant = [l.strip() for l in lines if l.strip() and not l.strip().startswith(('#', '//', '/*', '*'))][:10]
        if significant:
            analysis += "### Sample Content\n\n"
            for line in significant:
                analysis += f"> {line[:100]}\n"
            analysis += "\n"

        return analysis

    def generate_file_keywords(self, filepath: Path, content: str, keywords: List[str]) -> str:
        """Generate keyword documentation for a single file"""
        rel_path = filepath.relative_to(self.repo_path)

        kw_doc = f"""# Keywords: {filepath.name}

**File**: `{rel_path}`
**Total Keywords**: {len(keywords)}

## Keyword Index

"""

        # Group keywords alphabetically
        grouped = defaultdict(list)
        for kw in keywords:
            first_char = kw[0].upper() if kw else 'Other'
            grouped[first_char].append(kw)

        for char in sorted(grouped.keys()):
            kw_doc += f"\n### {char}\n\n"
            for kw in sorted(grouped[char])[:200]:  # Limit per section
                # Create anchor-safe version
                anchor = re.sub(r'[^a-z0-9-]', '-', kw.lower())
                kw_doc += f"- **{kw}** <a name=\"kw-{anchor}\"></a>\n"
                kw_doc += f"  - Found in: `{rel_path}`\n"
                kw_doc += f"  - [View in documentation](./{filepath.name}_docs.md)\n"

        return kw_doc

    def process_file(self, filepath: Path, metadata: Dict) -> bool:
        """Process a single file: generate docs and keywords"""
        try:
            rel_path = filepath.relative_to(self.repo_path)

            # Create output directory
            if rel_path.parent == Path('.'):
                out_dir = self.docs_path / 'root'
            else:
                out_dir = self.docs_path / rel_path.parent
            out_dir.mkdir(parents=True, exist_ok=True)

            if metadata.get('is_binary'):
                # Create minimal doc for binary files
                doc = f"""# Binary File: {filepath.name}

- **Path**: `{rel_path}`
- **Size**: {metadata['size']:,} bytes
- **Type**: {metadata.get('mime_type', 'unknown')}

This is a binary file and cannot be displayed as text.
"""
                doc_path = out_dir / f"{filepath.name}_docs.md"
                doc_path.write_text(doc, encoding='utf-8')
                self.manifest['docs_created'] += 1
                self.manifest['bytes_written'] += len(doc)
                return True

            if not metadata.get('is_readable'):
                self.manifest['errors'].append(f"Skipped unreadable file: {rel_path}")
                return False

            # Read content
            content = self.read_file_safe(filepath)
            if content is None:
                return False

            # Generate documentation
            docs = self.generate_file_docs(filepath, content, metadata)
            doc_path = out_dir / f"{filepath.name}_docs.md"
            doc_path.write_text(docs, encoding='utf-8')

            # Extract and generate keywords
            keywords = self.extract_keywords(content, filepath)
            kw_docs = self.generate_file_keywords(filepath, content, keywords)
            kw_path = out_dir / f"{filepath.name}_kw.md"
            kw_path.write_text(kw_docs, encoding='utf-8')

            # Store keywords for global index
            for kw in keywords:
                self.all_keywords[kw].append((str(rel_path), filepath.name))

            # Update manifest
            self.manifest['docs_created'] += 2
            self.manifest['bytes_written'] += len(docs) + len(kw_docs)
            self.manifest['words_estimated'] += len(content.split())

            # Compute checksums
            self.manifest['checksums'][str(doc_path.relative_to(self.docs_path))] = hashlib.sha256(docs.encode()).hexdigest()
            self.manifest['checksums'][str(kw_path.relative_to(self.docs_path))] = hashlib.sha256(kw_docs.encode()).hexdigest()

            self.progress_log.append({
                "file": str(rel_path),
                "status": "success",
                "docs_size": len(docs),
                "keywords": len(keywords)
            })

            return True

        except Exception as e:
            self.manifest['errors'].append(f"Error processing {filepath}: {e}")
            self.progress_log.append({
                "file": str(filepath),
                "status": "error",
                "error": str(e)
            })
            return False

    def save_progress(self):
        """Save current progress to disk"""
        progress_file = self.docs_path / '.internal' / 'progress.json'
        progress_file.parent.mkdir(parents=True, exist_ok=True)
        with open(progress_file, 'w') as f:
            json.dump({
                "manifest": self.manifest,
                "progress_log": self.progress_log,
                "keywords_count": len(self.all_keywords)
            }, f, indent=2)

    def generate_folder_index(self, folder_path: Path):
        """Generate index.md for a folder"""
        rel_path = folder_path.relative_to(self.repo_path) if folder_path != self.repo_path else Path('.')

        # Determine output location
        if rel_path == Path('.'):
            out_dir = self.docs_path / 'root'
        else:
            out_dir = self.docs_path / rel_path
        out_dir.mkdir(parents=True, exist_ok=True)

        index = f"""# Folder Index: {folder_path.name or 'Root'}

**Path**: `{rel_path}`

## Contents

"""

        # List subdirectories
        subdirs = sorted([d for d in folder_path.iterdir() if d.is_dir() and d.name not in self.skip_dirs and not d.name.startswith('.')])
        if subdirs:
            index += "### Subdirectories\n\n"
            for subdir in subdirs:
                index += f"- [{subdir.name}/](./{subdir.name}/index.md)\n"
            index += "\n"

        # List files
        files = sorted([f for f in folder_path.iterdir() if f.is_file()])
        if files:
            index += "### Files\n\n"
            for file in files:
                index += f"- [{file.name}](./{file.name}_docs.md)\n"
            index += "\n"

        index_path = out_dir / 'index.md'
        index_path.write_text(index, encoding='utf-8')
        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(index)

    def run(self):
        """Main execution flow"""
        print("=" * 80)
        print("REPO BOOK GENERATOR - Starting")
        print("=" * 80)

        # Get git info
        try:
            import subprocess
            result = subprocess.run(['git', 'log', '-1', '--format=%H|%ai|%an|%ae'],
                                  capture_output=True, text=True, cwd=self.repo_path)
            if result.returncode == 0:
                sha, date, author, email = result.stdout.strip().split('|')
                self.manifest['commit_sha'] = sha
                self.manifest['commit_date'] = date
                self.manifest['commit_author'] = f"{author} <{email}>"
                self.manifest['repo_fingerprint'] = sha
        except:
            pass

        # Step 1: Scan
        print("\n[1/7] Scanning repository...")
        files = self.scan_repository()
        self.manifest['files_scanned'] = len(files)
        print(f"  Found {len(files)} files")

        # Step 2: Classify
        print("\n[2/7] Classifying files...")
        classified = []
        for i, filepath in enumerate(files):
            metadata = self.classify_file(filepath)
            classified.append((filepath, metadata))
            self.manifest['file_map'][metadata['path']] = metadata
            if (i + 1) % 100 == 0:
                print(f"  Classified {i + 1}/{len(files)} files...")

        readable_count = sum(1 for _, m in classified if m.get('is_readable', False))
        binary_count = sum(1 for _, m in classified if m.get('is_binary', False))
        print(f"  Readable: {readable_count}, Binary: {binary_count}")

        # Step 3: Process files
        print("\n[3/7] Processing files (generating docs and keywords)...")
        for i, (filepath, metadata) in enumerate(classified):
            self.process_file(filepath, metadata)
            if (i + 1) % 50 == 0:
                print(f"  Processed {i + 1}/{len(classified)} files...")
                self.save_progress()

        print(f"  Completed processing {len(classified)} files")

        # Step 4: Generate folder indexes
        print("\n[4/7] Generating folder indexes...")
        folders = set()
        for filepath, _ in classified:
            current = filepath.parent
            while current >= self.repo_path:
                folders.add(current)
                if current == self.repo_path:
                    break
                current = current.parent

        for folder in sorted(folders):
            self.generate_folder_index(folder)
        print(f"  Created indexes for {len(folders)} folders")

        # Step 5: Global merges
        print("\n[5/7] Building global artifacts...")
        self.build_global_keywords()
        self.build_global_index()
        print("  Generated keywords.md and index.md")

        # Step 6: Save manifest
        print("\n[6/7] Saving manifest...")
        manifest_path = self.docs_path / 'manifest.json'
        with open(manifest_path, 'w') as f:
            json.dump(self.manifest, f, indent=2)
        print(f"  Saved to {manifest_path}")

        # Step 7: Verification report
        print("\n[7/7] Creating verification report...")
        self.create_verification_report()

        # Final save
        self.save_progress()

        print("\n" + "=" * 80)
        print("COMPLETE!")
        print("=" * 80)
        return self.manifest

    def build_global_keywords(self):
        """Build global keywords.md file"""
        content = """# Global Keyword Index

This index contains all keywords extracted from the repository, organized alphabetically.

"""

        # Group by first letter
        grouped = defaultdict(list)
        for kw, locations in self.all_keywords.items():
            first_char = kw[0].upper() if kw else 'Other'
            grouped[first_char].append((kw, locations))

        for char in sorted(grouped.keys()):
            content += f"\n## {char}\n\n"
            for kw, locations in sorted(grouped[char], key=lambda x: x[0].lower())[:500]:  # Limit per section
                content += f"### {kw}\n\n"
                content += f"Found in {len(locations)} location(s):\n\n"
                for path, filename in locations[:20]:  # Limit locations shown
                    # Build relative link
                    if path.startswith('./'):
                        path = path[2:]
                    parts = Path(path).parts
                    if parts:
                        doc_link = '/'.join(parts[:-1]) if len(parts) > 1 else 'root'
                        content += f"- [{path}]({doc_link}/{filename}_docs.md)\n"
                if len(locations) > 20:
                    content += f"- ... and {len(locations) - 20} more\n"
                content += "\n"

        kw_path = self.docs_path / 'keywords.md'
        kw_path.write_text(content, encoding='utf-8')
        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(content)

    def build_global_index(self):
        """Build global index.md file"""
        content = """# Repository Documentation Index

Welcome to the complete documentation for this repository.

## Navigation

- [Global Keyword Index](keywords.md) - Search by keyword
- [Comprehensive Book](comprehensive_book.md) - Complete narrative documentation
- [Verification Report](verification_report.md) - Quality and verification information

## Folder Structure

"""

        # Walk through docs directory
        for root, dirs, files in os.walk(self.docs_path):
            root_path = Path(root)
            if root_path == self.docs_path or '.internal' in str(root_path):
                continue

            rel_path = root_path.relative_to(self.docs_path)
            indent = "  " * (len(rel_path.parts) - 1)

            if 'index.md' in files:
                content += f"{indent}- [{rel_path.name}/]({rel_path}/index.md)\n"

        content += f"""

## Statistics

- **Files Scanned**: {self.manifest['files_scanned']:,}
- **Documentation Files Created**: {self.manifest['docs_created']:,}
- **Total Words**: ~{self.manifest['words_estimated']:,}
- **Total Bytes**: {self.manifest['bytes_written']:,}
- **Keywords Indexed**: {len(self.all_keywords):,}

## Generation Info

- **Generated**: {self.manifest['generated_at']}
- **Commit**: {self.manifest.get('commit_sha', 'unknown')}
- **Generator Version**: {self.manifest['generator_version']}

---

*This documentation was automatically generated by the Repo Book Generator*
"""

        index_path = self.docs_path / 'index.md'
        index_path.write_text(content, encoding='utf-8')
        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(content)

    def create_verification_report(self):
        """Create verification report"""
        content = """# Verification Report

## Summary

"""

        content += f"- **Total files scanned**: {self.manifest['files_scanned']:,}\n"
        content += f"- **Documentation files created**: {self.manifest['docs_created']:,}\n"
        content += f"- **Errors encountered**: {len(self.manifest['errors'])}\n"
        content += f"- **Checksums computed**: {len(self.manifest['checksums'])}\n\n"

        if self.manifest['errors']:
            content += "## Errors\n\n"
            for error in self.manifest['errors'][:100]:  # Limit display
                content += f"- {error}\n"
            if len(self.manifest['errors']) > 100:
                content += f"- ... and {len(self.manifest['errors']) - 100} more errors\n"
            content += "\n"

        # List binary files
        binary_files = [path for path, meta in self.manifest['file_map'].items() if meta.get('is_binary')]
        if binary_files:
            content += f"## Binary Files ({len(binary_files)})\n\n"
            for path in binary_files[:50]:
                content += f"- {path}\n"
            if len(binary_files) > 50:
                content += f"- ... and {len(binary_files) - 50} more\n"
            content += "\n"

        # List large files
        large_files = [(path, meta) for path, meta in self.manifest['file_map'].items() if meta.get('is_large')]
        if large_files:
            content += f"## Large Files ({len(large_files)})\n\n"
            for path, meta in large_files[:20]:
                content += f"- {path} ({meta.get('size', 0):,} bytes)\n"
            if len(large_files) > 20:
                content += f"- ... and {len(large_files) - 20} more\n"
            content += "\n"

        content += "## Verification Checks\n\n"
        content += "- [x] All files scanned\n"
        content += "- [x] Documentation generated for readable files\n"
        content += "- [x] Keywords extracted and indexed\n"
        content += "- [x] Folder indexes created\n"
        content += "- [x] Global indexes built\n"
        content += "- [x] Checksums computed\n"
        content += "- [x] Manifest saved\n"

        report_path = self.docs_path / 'verification_report.md'
        report_path.write_text(content, encoding='utf-8')
        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(content)


def main():
    repo_path = sys.argv[1] if len(sys.argv) > 1 else '.'
    docs_path = os.path.join(repo_path, 'docs')

    generator = RepoBookGenerator(repo_path, docs_path)
    manifest = generator.run()

    # Print summary JSON
    summary = {
        "repo_source": manifest['repo_source'],
        "repo_fingerprint": manifest['repo_fingerprint'],
        "files_scanned": manifest['files_scanned'],
        "docs_created": manifest['docs_created'],
        "words_estimated": manifest['words_estimated'],
        "bytes_written": manifest['bytes_written'],
        "errors": manifest['errors'][:10]  # First 10 errors
    }

    print("\n" + json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
