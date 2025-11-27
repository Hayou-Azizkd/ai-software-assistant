"""Validation utilities for different file types and content."""

import json
import yaml
import ast
import logging
from pathlib import Path
from typing import Optional, Tuple

logger = logging.getLogger(__name__)


def validate_json(content: str) -> Tuple[bool, Optional[str]]:
    """Validate JSON content."""
    try:
        json.loads(content)
        return True, None
    except json.JSONDecodeError as e:
        return False, str(e)


def validate_yaml(content: str) -> Tuple[bool, Optional[str]]:
    """Validate YAML content."""
    try:
        yaml.safe_load(content)
        return True, None
    except yaml.YAMLError as e:
        return False, str(e)


def validate_python(code: str) -> Tuple[bool, Optional[str]]:
    """Validate Python code syntax using AST parsing."""
    try:
        ast.parse(code)
        return True, None
    except SyntaxError as e:
        return False, str(e)


def check_file_exists(path: Path) -> bool:
    """Check if file exists."""
    exists = Path(path).exists()
    if not exists:
        logger.warning(f"File not found: {path}")
    return exists


def validate_markdown(content: str) -> Tuple[bool, Optional[str]]:
    """Basic markdown validation."""
    if not content.strip():
        return False, "Empty content"
    return True, None

