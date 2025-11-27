"""Main orchestrator for coordinating all AI agents."""

import logging
from pathlib import Path
from typing import Dict, Optional

from src.agents.requirements_engineer import RequirementsEngineerAgent
from src.agents.architecture_designer import ArchitectureDesignerAgent
from src.agents.code_engineer import CodeEngineerAgent
from src.agents.devops_agent import DevOpsAgent
from src.utils.logging_config import logger
from src.utils.config import settings


class OrchestratorAgent:
    """
    Central coordinator managing the workflow execution across all agents.
    
    Responsibilities:
    - Parse user intent
    - Delegate tasks to specialized agents
    - Maintain workflow state
    - Validate outputs
    - Handle error recovery
    """
    
    def __init__(self):
        """Initialize the Orchestrator with all specialized agents."""
        self.logger = logging.getLogger(f"{__name__}.OrchestratorAgent")
        
        # Initialize agents
        self.requirements_agent = RequirementsEngineerAgent()
        self.architecture_agent = ArchitectureDesignerAgent()
        self.code_agent = CodeEngineerAgent()
        self.devops_agent = DevOpsAgent()
        
        self.logger.info("Orchestrator initialized with all agents")
    
    def execute_full_workflow(
        self,
        project_brief: str,
        output_dir: Path,
        language: str = "python",
        skip_tests: bool = False
    ) -> Dict[str, Path]:
        """
        Execute complete end-to-end workflow.
        
        Args:
            project_brief: Raw project description
            output_dir: Directory for output artifacts
            language: Target programming language (python, node, java)
            skip_tests: Skip test execution (still generates test files)
            
        Returns:
            Dictionary mapping artifact types to file paths
        """
        self.logger.info(f"Starting full workflow execution (language: {language})")
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        artifacts = {}
        
        try:
            # Step 1: Requirements Engineering
            self.logger.info("Step 1: Generating requirements")
            requirements = self.requirements_agent.execute(project_brief)
            requirements_file = output_dir / "requirements.md"
            self.requirements_agent.write_output(requirements, requirements_file)
            artifacts["requirements"] = requirements_file
            
            # Step 2: Architecture Design
            self.logger.info("Step 2: Generating architecture")
            requirements_content = requirements_file.read_text(encoding='utf-8')
            architecture = self.architecture_agent.execute(requirements_content)
            architecture_file = output_dir / "architecture.md"
            self.architecture_agent.write_output(architecture, architecture_file)
            artifacts["architecture"] = architecture_file
            
            # Step 3: Code Generation (with language support)
            self.logger.info(f"Step 3: Generating {language} code")
            architecture_content = architecture_file.read_text(encoding='utf-8')
            code = self.code_agent.execute(architecture_content, language=language)
            code_dir = output_dir / "src"
            self.code_agent.write_output(code, code_dir, skip_tests=skip_tests)
            artifacts["code"] = code_dir
            
            # Step 4: DevOps Configuration (with language support)
            self.logger.info("Step 4: Generating deployment configs")
            devops_configs = self.devops_agent.execute(architecture_content, language=language)
            deployment_dir = output_dir / "deployment"
            self.devops_agent.write_output(devops_configs, deployment_dir)
            artifacts["deployment"] = deployment_dir
            
            self.logger.info("Full workflow completed successfully")
            return artifacts
            
        except Exception as e:
            self.logger.error(f"Workflow failed: {e}")
            raise
    
    def execute_single_stage(
        self,
        stage: str,
        input_data: str,
        output_path: Path
    ) -> Path:
        """
        Execute a single stage of the workflow.
        
        Args:
            stage: Stage name (requirements, architecture, code, devops)
            input_data: Input content for the stage
            output_path: Where to write output
            
        Returns:
            Path to output file
        """
        self.logger.info(f"Executing stage: {stage}")
        
        if stage == "requirements":
            result = self.requirements_agent.execute(input_data)
            self.requirements_agent.write_output(result, output_path)
        elif stage == "architecture":
            result = self.architecture_agent.execute(input_data)
            self.architecture_agent.write_output(result, output_path)
        elif stage == "code":
            result = self.code_agent.execute(input_data)
            self.code_agent.write_output(result, output_path)
        elif stage == "devops":
            result = self.devops_agent.execute(input_data)
            self.devops_agent.write_output(result, output_path)
        else:
            raise ValueError(f"Unknown stage: {stage}")
        
        return output_path


if __name__ == "__main__":
    # Example usage
    orchestrator = OrchestratorAgent()
    print("Orchestrator ready")

