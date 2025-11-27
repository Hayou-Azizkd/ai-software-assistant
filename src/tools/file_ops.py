"""File operation utilities."""

from pathlib import Path
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


def read_file(path: Path) -> str:
    """Read file contents."""
    return Path(path).read_text(encoding='utf-8')


def write_file(path: Path, content: str) -> None:
    """Write content to file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(content, encoding='utf-8')
    logger.info(f"Wrote file: {path}")


def create_directory(path: Path) -> None:
    """Create directory if it doesn't exist."""
    Path(path).mkdir(parents=True, exist_ok=True)


def list_files(directory: Path, pattern: str = "*") -> List[Path]:
    """List files in directory matching pattern."""
    return list(Path(directory).glob(pattern))


def check_file_exists(path: Path) -> bool:
    """Check if file exists."""
    return Path(path).exists()

