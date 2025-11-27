"""DevOps file writer for creating deployment configuration files."""

import logging
import os
import stat
from pathlib import Path
from typing import List, Dict, Set
from src.tools.devops_parser import ConfigFile

logger = logging.getLogger(__name__)


class DeploymentStructureWriter:
    """
    Writes deployment configuration files with proper structure and permissions.
    
    Creates:
    - deployment/ directory with Docker files
    - .github/workflows/ directory with CI/CD workflows
    - scripts/ directory with deployment scripts
    - Sets executable permissions for shell scripts
    """
    
    def __init__(self, base_dir: Path, language: str = "python"):
        """
        Initialize the writer.
        
        Args:
            base_dir: Base output directory for the deployment files
            language: Target programming language
        """
        self.base_dir = Path(base_dir)
        self.language = language
        self.logger = logging.getLogger(f"{__name__}.DeploymentStructureWriter")
        self.created_files: List[Path] = []
        self.created_dirs: Set[Path] = set()
    
    def write_deployment(self, config_files: List[ConfigFile]) -> Dict[str, any]:
        """
        Write complete deployment structure from config files.
        
        Args:
            config_files: List of ConfigFile objects to write
            
        Returns:
            Dictionary with statistics about created files
        """
        self.logger.info(f"Writing deployment structure to {self.base_dir}")
        
        # Ensure base directory exists
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
        # Write each config file
        for config_file in config_files:
            self._write_config_file(config_file)
        
        # Create deployment README
        self._create_deployment_readme()
        
        # Generate summary
        stats = {
            "total_files": len(self.created_files),
            "total_directories": len(self.created_dirs),
            "files": [str(f.relative_to(self.base_dir)) for f in self.created_files],
            "directories": [str(d.relative_to(self.base_dir)) for d in self.created_dirs]
        }
        
        self.logger.info(
            f"Created {stats['total_files']} files in {stats['total_directories']} directories"
        )
        
        return stats
    
    def _write_config_file(self, config_file: ConfigFile) -> None:
        """
        Write a single configuration file.
        
        Args:
            config_file: ConfigFile to write
        """
        file_path = self.base_dir / config_file.file_path
        
        # Create parent directories
        file_path.parent.mkdir(parents=True, exist_ok=True)
        self.created_dirs.add(file_path.parent)
        
        # Write the file
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                # Don't add header comments to config files as they may break syntax
                f.write(config_file.content)
                
                # Ensure file ends with newline
                if not config_file.content.endswith('\n'):
                    f.write('\n')
            
            # Set executable permissions for shell scripts
            if config_file.is_executable:
                self._make_executable(file_path)
            
            self.created_files.append(file_path)
            self.logger.debug(f"Wrote: {file_path.relative_to(self.base_dir)}")
            
        except Exception as e:
            self.logger.error(f"ERROR: Failed to write {file_path}: {e}")
    
    def _make_executable(self, file_path: Path) -> None:
        """
        Make a file executable.
        
        Args:
            file_path: Path to the file to make executable
        """
        try:
            # Get current permissions
            current_permissions = os.stat(file_path).st_mode
            # Add execute permissions for owner, group, and others
            os.chmod(file_path, current_permissions | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            self.logger.debug(f"Made executable: {file_path.relative_to(self.base_dir)}")
        except Exception as e:
            self.logger.warning(f"WARNING: Failed to make {file_path} executable: {e}")
    
    def _create_deployment_readme(self) -> None:
        """Create a README.md file for the deployment directory."""
        
        # Determine deployment instructions based on language
        if self.language == "python":
            install_cmd = "pip install -r requirements.txt"
            run_cmd = "python app.py"
        elif self.language == "node":
            install_cmd = "npm install"
            run_cmd = "npm start"
        elif self.language == "java":
            install_cmd = "./gradlew build"
            run_cmd = "./gradlew run"
        else:
            install_cmd = "# See documentation"
            run_cmd = "# See documentation"
        
        readme_content = f"""# Deployment Configuration

*Auto-generated deployment configuration files*

## Contents

This directory contains all deployment and CI/CD configuration files for the project:

- **Dockerfile** - Container image definition
- **docker-compose.yml** - Multi-service orchestration
- **.github/workflows/** - CI/CD pipelines
- **scripts/** - Deployment and maintenance scripts

## Quick Start

### Build and Run with Docker

```bash
# Build the Docker image
docker build -t myapp .

# Run the container
docker run -p 8000:8000 myapp
```

### Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Local Development

### Prerequisites

- Docker 24+ and docker-compose
- {self.language.capitalize()} runtime (for local development)

### Setup

```bash
# Install dependencies
{install_cmd}

# Run locally
{run_cmd}
```

## Deployment Scripts

### Deploy to Production

```bash
# Run the deployment script
./scripts/deploy.sh
```

### Health Checks

```bash
# Check application health
./scripts/health-check.sh
```

## CI/CD

GitHub Actions workflows are configured in `.github/workflows/`:

- **Continuous Integration** - Runs tests on every push
- **Continuous Deployment** - Deploys on successful merge to main

## Docker Configuration

### Multi-Stage Build

The Dockerfile uses a multi-stage build process:

1. **Builder Stage** - Install dependencies and build
2. **Production Stage** - Copy artifacts and run

This approach:
- Reduces final image size
- Improves security
- Speeds up deployments

### Environment Variables

Configure the application using environment variables:

```bash
# Example .env file
DATABASE_URL=postgresql://user:pass@localhost/db
API_KEY=your_api_key_here
LOG_LEVEL=info
```

## Configuration Files

### Dockerfile

Defines the container image with optimized layers for fast builds and small size.

### docker-compose.yml

Orchestrates multiple services:
- Application service
- Database service (if applicable)
- Cache service (if applicable)

### GitHub Actions Workflows

Automated CI/CD pipelines that:
- Run tests on pull requests
- Build Docker images
- Deploy to production

## Security

- Container runs as non-root user
- Minimal base image (Alpine/Slim)
- Security scanning in CI/CD
- Secrets managed via environment variables

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [GitHub Actions Documentation](https://docs.github.com/actions)

---

*Generated on {self._get_timestamp()}*
"""
        
        readme_file = self.base_dir / 'DEPLOYMENT_README.md'
        
        try:
            with open(readme_file, 'w', encoding='utf-8') as f:
                f.write(readme_content)
            
            self.created_files.append(readme_file)
            self.logger.info("Created DEPLOYMENT_README.md")
            
        except Exception as e:
            self.logger.error(f"ERROR: Failed to create DEPLOYMENT_README.md: {e}")
    
    def _get_timestamp(self) -> str:
        """Get current timestamp as string."""
        from datetime import datetime
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def get_summary(self) -> str:
        """
        Get a summary of created files.
        
        Returns:
            Formatted summary string
        """
        summary = []
        summary.append(f"\n{'='*60}")
        summary.append(f"Deployment Structure Created")
        summary.append(f"{'='*60}")
        summary.append(f"\nBase Directory: {self.base_dir}")
        summary.append(f"Files Created: {len(self.created_files)}")
        summary.append(f"Directories Created: {len(self.created_dirs)}")
        summary.append(f"\nFile List:")
        
        # Group files by type
        dockerfiles = []
        compose_files = []
        workflows = []
        scripts = []
        other = []
        
        for file_path in sorted(self.created_files):
            rel_path = file_path.relative_to(self.base_dir)
            size = file_path.stat().st_size
            
            if 'Dockerfile' in str(rel_path):
                dockerfiles.append((rel_path, size))
            elif 'compose' in str(rel_path):
                compose_files.append((rel_path, size))
            elif 'workflows' in str(rel_path):
                workflows.append((rel_path, size))
            elif 'scripts' in str(rel_path):
                scripts.append((rel_path, size))
            else:
                other.append((rel_path, size))
        
        # Print organized list
        if dockerfiles:
            summary.append(f"\n  Docker Files:")
            for path, size in dockerfiles:
                summary.append(f"    • {path} ({size} bytes)")
        
        if compose_files:
            summary.append(f"\n  Compose Files:")
            for path, size in compose_files:
                summary.append(f"    • {path} ({size} bytes)")
        
        if workflows:
            summary.append(f"\n  CI/CD Workflows:")
            for path, size in workflows:
                summary.append(f"    • {path} ({size} bytes)")
        
        if scripts:
            summary.append(f"\n  Scripts:")
            for path, size in scripts:
                exec_mark = " (executable)" if os.access(self.base_dir / path, os.X_OK) else ""
                summary.append(f"    • {path} ({size} bytes){exec_mark}")
        
        if other:
            summary.append(f"\n  Other Files:")
            for path, size in other:
                summary.append(f"    • {path} ({size} bytes)")
        
        summary.append(f"\n{'='*60}\n")
        
        return '\n'.join(summary)


if __name__ == "__main__":
    # Test the writer
    from src.tools.devops_parser import ConfigFile
    
    test_files = [
        ConfigFile(
            content='FROM python:3.11-slim\nWORKDIR /app\nCOPY . .\nCMD ["python", "app.py"]',
            file_path=Path('Dockerfile'),
            file_type='dockerfile'
        ),
        ConfigFile(
            content='version: "3.8"\nservices:\n  app:\n    build: .\n    ports:\n      - "8000:8000"',
            file_path=Path('docker-compose.yml'),
            file_type='compose'
        ),
        ConfigFile(
            content='#!/bin/bash\nset -e\ndocker-compose up -d\necho "Deployed!"',
            file_path=Path('scripts/deploy.sh'),
            file_type='script'
        )
    ]
    
    writer = DeploymentStructureWriter(Path('test_deployment_output'))
    stats = writer.write_deployment(test_files)
    
    print(writer.get_summary())

