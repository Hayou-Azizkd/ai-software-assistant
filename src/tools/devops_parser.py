"""DevOps configuration parser for extracting deployment files from LLM output."""

import re
import logging
from typing import List, Dict, Optional
from pathlib import Path
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class ConfigFile:
    """Represents a configuration file extracted from markdown."""
    content: str
    file_path: Path
    file_type: str  # dockerfile, compose, workflow, script
    line_number: int = 0
    
    @property
    def is_executable(self) -> bool:
        """Check if this file should be executable."""
        return self.file_path.suffix == '.sh'
    
    @property
    def is_yaml(self) -> bool:
        """Check if this is a YAML file."""
        return self.file_path.suffix in ['.yml', '.yaml']
    
    @property
    def is_dockerfile(self) -> bool:
        """Check if this is a Dockerfile."""
        return self.file_path.name in ['Dockerfile', 'Dockerfile.dev', 'Dockerfile.prod']


class DevOpsConfigParser:
    """
    Parser for extracting deployment configuration files from LLM markdown output.
    
    Supports multiple file types:
    - Dockerfiles
    - docker-compose.yml
    - GitHub Actions workflows
    - Shell scripts (deploy.sh, health-check.sh)
    - CI/CD configuration files
    """
    
    def __init__(self):
        """Initialize the parser."""
        self.logger = logging.getLogger(f"{__name__}.DevOpsConfigParser")
    
    def parse(self, markdown_text: str) -> List[ConfigFile]:
        """
        Parse markdown text and extract configuration files.
        
        Args:
            markdown_text: Markdown-formatted text with config files
            
        Returns:
            List of ConfigFile objects
        """
        self.logger.info("Parsing markdown text for deployment configuration files")
        
        config_files = []
        
        # Extract all code blocks with context
        # Support various fence types: yaml, dockerfile, bash, sh
        pattern = r'```(?:yaml|yml|dockerfile|bash|sh|json)?\n(.*?)```'
        matches = re.finditer(pattern, markdown_text, re.DOTALL)
        
        for match in matches:
            content = match.group(1).strip()
            line_number = markdown_text[:match.start()].count('\n')
            
            # Get context before the code block (for file path detection)
            context_start = max(0, match.start() - 300)
            context = markdown_text[context_start:match.start()]
            
            # Detect file path and type
            file_path, file_type = self._detect_file_info(content, context)
            
            if file_path:
                config_file = ConfigFile(
                    content=content,
                    file_path=file_path,
                    file_type=file_type,
                    line_number=line_number
                )
                
                config_files.append(config_file)
                self.logger.debug(f"Extracted config file: {file_path} ({file_type})")
        
        self.logger.info(f"Extracted {len(config_files)} configuration files")
        return config_files
    
    def _detect_file_info(self, content: str, context: str) -> tuple[Optional[Path], str]:
        """
        Detect file path and type from content or context.
        
        Args:
            content: The configuration content
            context: Text before the config block
            
        Returns:
            Tuple of (Path, file_type) or (None, "unknown")
        """
        # Pattern 1: Explicit FILE: marker in context
        file_marker = re.search(r'FILE:\s*([^\n]+)', context, re.IGNORECASE)
        if file_marker:
            file_path_str = file_marker.group(1).strip()
            file_path = Path(file_path_str)
            file_type = self._determine_file_type(file_path, content)
            return file_path, file_type
        
        # Pattern 2: Infer from content
        inferred_path, file_type = self._infer_from_content(content, context)
        if inferred_path:
            return inferred_path, file_type
        
        # Pattern 3: Check context for section headers
        section = re.search(r'##\s+(.+?)(?:\n|$)', context, re.IGNORECASE)
        if section:
            section_title = section.group(1).strip().lower()
            
            if 'dockerfile' in section_title:
                return Path('Dockerfile'), 'dockerfile'
            elif 'docker-compose' in section_title or 'compose' in section_title:
                return Path('docker-compose.yml'), 'compose'
            elif 'github' in section_title or 'ci' in section_title or 'workflow' in section_title:
                return Path('.github/workflows/ci.yml'), 'workflow'
            elif 'deploy' in section_title and 'script' in section_title:
                return Path('scripts/deploy.sh'), 'script'
            elif 'health' in section_title:
                return Path('scripts/health-check.sh'), 'script'
        
        return None, "unknown"
    
    def _infer_from_content(self, content: str, context: str) -> tuple[Optional[Path], str]:
        """
        Infer file path and type from content patterns.
        
        Args:
            content: Configuration file content
            context: Context text
            
        Returns:
            Tuple of (Path, file_type) or (None, "unknown")
        """
        # Check for Dockerfile
        if content.startswith('FROM ') or 'FROM ' in content[:100]:
            return Path('Dockerfile'), 'dockerfile'
        
        # Check for docker-compose
        if 'version:' in content and ('services:' in content or 'volumes:' in content):
            return Path('docker-compose.yml'), 'compose'
        
        # Check for GitHub Actions workflow
        if 'name:' in content and ('on:' in content or 'jobs:' in content):
            # Try to extract workflow name
            name_match = re.search(r'name:\s*["\']?([^"\'\n]+)', content)
            if name_match:
                workflow_name = name_match.group(1).strip().lower().replace(' ', '-')
                return Path(f'.github/workflows/{workflow_name}.yml'), 'workflow'
            return Path('.github/workflows/ci.yml'), 'workflow'
        
        # Check for shell scripts
        if content.startswith('#!/bin/bash') or content.startswith('#!/bin/sh'):
            # Try to determine script purpose from context
            context_lower = context.lower()
            if 'deploy' in context_lower:
                return Path('scripts/deploy.sh'), 'script'
            elif 'health' in context_lower or 'monitor' in context_lower:
                return Path('scripts/health-check.sh'), 'script'
            elif 'build' in context_lower:
                return Path('scripts/build.sh'), 'script'
            else:
                return Path('scripts/run.sh'), 'script'
        
        return None, "unknown"
    
    def _determine_file_type(self, file_path: Path, content: str) -> str:
        """
        Determine the file type from path and content.
        
        Args:
            file_path: Path to the file
            content: File content
            
        Returns:
            File type string
        """
        filename = file_path.name.lower()
        
        if 'dockerfile' in filename:
            return 'dockerfile'
        elif filename in ['docker-compose.yml', 'docker-compose.yaml', 'compose.yml', 'compose.yaml']:
            return 'compose'
        elif '.github/workflows' in str(file_path):
            return 'workflow'
        elif file_path.suffix == '.sh':
            return 'script'
        elif file_path.suffix in ['.yml', '.yaml']:
            return 'yaml'
        elif file_path.suffix == '.json':
            return 'json'
        else:
            return 'config'
    
    def organize_by_type(self, config_files: List[ConfigFile]) -> Dict[str, List[ConfigFile]]:
        """
        Organize configuration files by type.
        
        Args:
            config_files: List of ConfigFile objects
            
        Returns:
            Dictionary mapping file types to lists of config files
        """
        organized = {}
        
        for config_file in config_files:
            file_type = config_file.file_type
            if file_type not in organized:
                organized[file_type] = []
            organized[file_type].append(config_file)
        
        self.logger.info(f"Organized into {len(organized)} file types")
        return organized
    
    def validate_files(self, config_files: List[ConfigFile]) -> tuple[List[ConfigFile], List[ConfigFile]]:
        """
        Validate configuration files for basic syntax.
        
        Args:
            config_files: List of ConfigFile objects
            
        Returns:
            Tuple of (valid_files, invalid_files)
        """
        valid = []
        invalid = []
        
        for config_file in config_files:
            if self._is_valid_config(config_file):
                valid.append(config_file)
                self.logger.debug(f"Valid: {config_file.file_path}")
            else:
                invalid.append(config_file)
                self.logger.warning(f"Invalid syntax: {config_file.file_path}")
        
        self.logger.info(f"Validation: {len(valid)} valid, {len(invalid)} invalid")
        return valid, invalid
    
    def _is_valid_config(self, config_file: ConfigFile) -> bool:
        """
        Check if a configuration file has valid syntax.
        
        Args:
            config_file: ConfigFile to validate
            
        Returns:
            True if valid, False otherwise
        """
        # Basic validation - check for non-empty content
        if not config_file.content or len(config_file.content.strip()) == 0:
            return False
        
        # Type-specific validation
        if config_file.file_type == 'dockerfile':
            # Dockerfile should have at least one FROM instruction
            return 'FROM ' in config_file.content
        
        elif config_file.file_type == 'compose':
            # docker-compose should have version or services
            return 'version:' in config_file.content or 'services:' in config_file.content
        
        elif config_file.file_type == 'workflow':
            # GitHub Actions should have name and jobs
            return 'name:' in config_file.content and 'jobs:' in config_file.content
        
        elif config_file.file_type == 'script':
            # Shell scripts should have shebang
            return config_file.content.startswith('#!')
        
        # For other types, just check non-empty
        return True


if __name__ == "__main__":
    # Test the parser
    test_markdown = """
Here's the Dockerfile:

FILE: Dockerfile
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

And the docker-compose file:

FILE: docker-compose.yml
```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
```

Deployment script:

FILE: scripts/deploy.sh
```bash
#!/bin/bash
set -e
docker-compose up -d
```
"""
    
    parser = DevOpsConfigParser()
    files = parser.parse(test_markdown)
    
    print(f"\nExtracted {len(files)} configuration files:\n")
    for config_file in files:
        print(f"  {config_file.file_path} ({config_file.file_type})")
        print(f"     Lines: {len(config_file.content.splitlines())}")
        print(f"     Executable: {config_file.is_executable}")
        print()

