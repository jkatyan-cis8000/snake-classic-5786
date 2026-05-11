#!/usr/bin/env python3
"""
Linter for enforcing layer architecture rules.
Exits 0 on success, 1 with detailed error list on failure.
"""

import ast
import os
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Layer definitions with allowed import dependencies
LAYERS = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
}

LAYER_DIRS = set(LAYERS.keys())
MAX_LINE_COUNT = 300
SRC_DIR = Path(__file__).parent / "src"


def get_layer_from_path(filepath: Path) -> str | None:
    """Extract the layer name from a file's path."""
    try:
        rel_path = filepath.relative_to(SRC_DIR)
        parts = rel_path.parts
        if len(parts) > 0 and parts[0] in LAYER_DIRS:
            return parts[0]
    except ValueError:
        pass
    return None


def get_imports(filepath: Path) -> List[str]:
    """Extract all import statements from a Python file."""
    imports = []
    try:
        content = filepath.read_text()
        tree = ast.parse(content)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except SyntaxError:
        pass
    return list(set(imports))


def count_lines(filepath: Path) -> int:
    """Count lines in a file."""
    try:
        return len(filepath.read_text().splitlines())
    except Exception:
        return 0


def find_python_files(src_dir: Path) -> List[Path]:
    """Find all Python files under src_dir."""
    return list(src_dir.rglob("*.py"))


def lint_file(filepath: Path) -> List[str]:
    """Lint a single file and return violations."""
    violations = []
    layer = get_layer_from_path(filepath)

    if layer is None:
        violations.append(
            f"{filepath}: file does not reside in a valid layer directory"
        )
        return violations

    # Check line count
    line_count = count_lines(filepath)
    if line_count > MAX_LINE_COUNT:
        violations.append(
            f"{filepath}:{line_count}: file exceeds {MAX_LINE_COUNT} lines ({line_count} lines)"
        )

    # Check imports
    imports = get_imports(filepath)
    allowed_imports = LAYERS[layer]

    for imp in imports:
        # Get the layer of the imported module
        imported_layer = None
        for layer_dir in LAYER_DIRS:
            if (SRC_DIR / layer_dir / f"{imp}.py").exists() or \
               (SRC_DIR / layer_dir / imp / "__init__.py").exists():
                imported_layer = layer_dir
                break

        if imported_layer and imported_layer not in allowed_imports:
            violations.append(
                f"{filepath}:1: import '{imp}' from layer '{imported_layer}' is not allowed in layer '{layer}'; allowed: {sorted(allowed_imports)}"
            )

    return violations


def main() -> int:
    """Run linting and return exit code."""
    violations = []

    # Find all Python files under src/
    python_files = find_python_files(SRC_DIR)

    for filepath in python_files:
        violations.extend(lint_file(filepath))

    if violations:
        print("Linting failed with the following violations:\n")
        for v in violations:
            print(f"  {v}")
        print(f"\n{len(violations)} violation(s) found.")
        return 1

    print("All files passed linting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
