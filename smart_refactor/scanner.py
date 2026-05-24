"""Code scanner - discovers files and extracts structural information."""

import os
from pathlib import Path


class CodeScanner:
    """Scans a directory for source files and extracts metadata."""

    SUPPORTED_EXTENSIONS = {".py", ".kt", ".java", ".js", ".ts", ".go", ".rs"}

    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)

    def discover_files(self) -> list[Path]:
        """Find all supported source files, excluding vendor/node_modules."""
        exclude = {"node_modules", ".git", "__pycache__", "venv", ".venv", "build"}
        files = []
        for path in self.root_dir.rglob("*"):
            if any(part in exclude for part in path.parts):
                continue
            if path.suffix in self.SUPPORTED_EXTENSIONS and path.is_file():
                files.append(path)
        return sorted(files)

    def extract_diff(self, days: int = 1) -> dict[str, str]:
        """Extract recent git diffs for changed files."""
        # TODO: implement git diff extraction
        return {}

    def read_file_context(self, file_path: Path, window: int = 3) -> dict:
        """Read file with surrounding context for better analysis."""
        # TODO: implement context-aware file reading
        return {"path": str(file_path), "content": "", "lines": 0}
