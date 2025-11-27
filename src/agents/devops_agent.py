"""DevOps Agent - Creates deployment and CI/CD infrastructure."""

import logging
from typing import Dict, Optional
from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from src.utils.config import settings
from src.config import get_language_profile


class DevOpsAgent:
    """
    Agent responsible for creating deployment configurations.
    
    Capabilities:
    - Generate Dockerfiles
    - Create docker-compose configurations
    - Generate CI/CD pipelines
    - Create deployment scripts
    """
    
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        """Initialize DevOps Agent."""
        self.logger = logging.getLogger(f"{__name__}.DevOpsAgent")
        self.llm = llm or ChatOpenAI(
            model=settings.model_name,
            temperature=0.1,  # Extremely low for infra-as-code
            max_tokens=5000,
            openai_api_key=settings.openai_api_key
        )
        self.logger.info("DevOps Agent initialized")
    
    def execute(self, code_structure: str, language: str = "python") -> Dict[str, any]:
        """Generate deployment configurations.
        
        Args:
            code_structure: Architecture or code structure description
            language: Target programming language
        """
        self.logger.info(f"Starting deployment configuration generation (language: {language})")
        
        try:
            deployment_configs = self._generate_deployment_configs(code_structure, language)
            self.logger.info("Deployment configurations generated")
            return deployment_configs
        except Exception as e:
            self.logger.error(f"Deployment generation failed: {e}")
            raise
    
    def _generate_deployment_configs(self, code_structure: str, language: str) -> Dict[str, any]:
        """Generate deployment configurations using LLM."""
        
        # Get language profile for Docker config
        profile = get_language_profile(language)
        
        system_prompt = f"""You are a DevOps Engineer with expertise in Docker, CI/CD, and production deployments.

Generate deployment configurations for a {profile.name} project with CLEAR FILE MARKERS for each configuration file.

IMPORTANT: Use this EXACT format for each file:

FILE: Dockerfile
```dockerfile
FROM {profile.docker.base_image}
WORKDIR /app
...
```

FILE: docker-compose.yml
```yaml
version: '3.8'
services:
  app:
    ...
```

FILE: .github/workflows/ci.yml
```yaml
name: CI
on: [push, pull_request]
...
```

FILE: scripts/deploy.sh
```bash
#!/bin/bash
set -e
...
```

FILE: scripts/health-check.sh
```bash
#!/bin/bash
...
```

Requirements for {profile.name} deployment:
1. Start EVERY file with "FILE: path/to/file"
2. Use {profile.docker.base_image} as Docker base image
3. Multi-stage Dockerfile for production optimization
4. docker-compose.yml with proper service definitions
5. GitHub Actions workflow for CI/CD
6. Deployment script for automation
7. Health check script for monitoring
8. Run tests with: {profile.testing.test[0] if profile.testing.test else 'echo "No tests"'}
9. Follow {profile.name} best practices

Generate COMPLETE, PRODUCTION-READY configurations."""
        
        user_prompt = f"""Generate deployment configurations for this {profile.name} project:

CODE STRUCTURE:
{code_structure}

Create a complete deployment setup with:
- Dockerfile (multi-stage, optimized)
- docker-compose.yml (with all necessary services)
- .github/workflows/ci.yml (complete CI/CD pipeline)
- scripts/deploy.sh (deployment automation)
- scripts/health-check.sh (health monitoring)

Use the FILE: marker format for every configuration file. Make them production-ready and fully functional."""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "deployment_configs": response.content,
            "status": "generated",
            "language": language
        }
    
    def write_output(self, configs: Dict[str, any], output_dir: Path) -> None:
        """
        Write deployment configurations to files.
        
        Creates BOTH:
        1. deployment_configs.md - Full markdown backup (easy to review)
        2. Real configuration files (Dockerfile, docker-compose.yml, etc.)
        """
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Get language from configs
        language = configs.get("language", "python")
        
        # STEP 1: Write markdown file (KEEP original functionality)
        config_file = output_dir / "deployment_configs.md"
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(configs["deployment_configs"])
        self.logger.info(f"Markdown written to {config_file}")
        
        # STEP 2: Parse and create real deployment files (NEW functionality)
        try:
            from src.tools.devops_parser import DevOpsConfigParser
            from src.tools.devops_writer import DeploymentStructureWriter
            
            # Parse config files from markdown
            parser = DevOpsConfigParser()
            config_files = parser.parse(configs["deployment_configs"])
            
            if config_files:
                self.logger.info(f"Parsed {len(config_files)} configuration files")
                
                # Validate configs
                valid_files, invalid_files = parser.validate_files(config_files)
                
                if invalid_files:
                    self.logger.warning(
                        f"WARNING: {len(invalid_files)} files have invalid syntax, skipping them"
                    )
                
                if valid_files:
                    # Write deployment structure
                    writer = DeploymentStructureWriter(output_dir, language=language)
                    stats = writer.write_deployment(valid_files)
                    
                    # Log summary
                    self.logger.info(writer.get_summary())
                    self.logger.info(
                        f"Created {stats['total_files']} deployment files in "
                        f"{stats['total_directories']} directories"
                    )
                else:
                    self.logger.warning("WARNING: No valid configuration files to write")
            else:
                self.logger.warning("WARNING: No configuration files found in generated content")
                
        except Exception as e:
            self.logger.error(f"ERROR: Failed to create deployment files: {e}")
            self.logger.info("Markdown file is still available as backup")
        
        self.logger.info(f"All outputs written to {output_dir}")

