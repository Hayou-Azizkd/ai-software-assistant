"""Code execution utilities (sandboxed)."""

import subprocess
import logging
from pathlib import Path
from typing import Tuple, Optional

logger = logging.getLogger(__name__)


def run_command(
    cmd: str,
    cwd: Optional[Path] = None,
    timeout: int = 30
) -> Tuple[int, str, str]:
    """
    Execute shell command safely.
    
    Args:
        cmd: Command to execute
        cwd: Working directory
        timeout: Timeout in seconds
        
    Returns:
        Tuple of (exit_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            timeout=timeout,
            capture_output=True,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        logger.error(f"Command timed out: {cmd}")
        return -1, "", "Timeout"
    except Exception as e:
        logger.error(f"Command failed: {e}")
        return -1, "", str(e)


def run_tests(directory: Path) -> Tuple[bool, str]:
    """Run pytest test suite."""
    exit_code, stdout, stderr = run_command(
        f"pytest {directory} -v",
        timeout=60
    )
    success = exit_code == 0
    output = stdout + "\n" + stderr
    logger.info(f"Tests {'passed' if success else 'failed'}")
    return success, output


def lint_code(files: Path) -> Tuple[bool, str]:
    """Run pylint on code files."""
    exit_code, stdout, stderr = run_command(
        f"pylint {files}",
        timeout=60
    )
    output = stdout + "\n" + stderr
    logger.info(f"Linting completed with code {exit_code}")
    return exit_code == 0, output

