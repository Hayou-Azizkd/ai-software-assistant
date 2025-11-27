"""Code Engineer Agent - Generates code scaffolds and implementations."""

import logging
from typing import Dict, Optional
from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from src.utils.config import settings
from src.config import get_language_profile, LanguageProfile


class CodeEngineerAgent:
    """
    Agent responsible for generating code from architecture specifications.
    
    Capabilities:
    - Create directory structures
    - Generate code skeletons
    - Implement core functions
    - Generate unit tests
    """
    
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        """Initialize Code Engineer Agent."""
        self.logger = logging.getLogger(f"{__name__}.CodeEngineerAgent")
        self.llm = llm or ChatOpenAI(
            model=settings.model_name,
            temperature=0.2,  # Very low for code consistency
            max_tokens=3000,  # Reasonable for code generation
            openai_api_key=settings.openai_api_key
        )
        self.logger.info("Code Engineer Agent initialized")
    
    def execute(self, architecture: str, language: str = "python") -> Dict[str, any]:
        """
        Generate code from architecture.

        Args:
            architecture: Architecture specification
            language: Target programming language key
        """
        language_profile = get_language_profile(language)
        self.logger.info(
            "Starting code generation", extra={"language": language_profile.key}
        )
        
        try:
            code_artifacts = self._generate_code(architecture, language_profile)
            self.logger.info(
                "Code generated successfully", extra={"language": language_profile.key}
            )
            return code_artifacts
        except Exception as e:
            self.logger.error(f"Code generation failed: {e}")
            raise
    
    def _generate_code(
        self, architecture: str, profile: LanguageProfile
    ) -> Dict[str, any]:
        """Generate code using LLM for the requested language."""
        
        system_prompt = profile.prompts.system
        user_prompt = profile.prompts.user.format(architecture=architecture)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "code_content": response.content,
            "status": "generated",
            "language": profile.key,
        }

    def write_output(self, code_artifacts: Dict[str, any], output_dir: Path, skip_tests: bool = False) -> None:
        """
        Write generated code to files.
        
        Creates BOTH:
        1. generated_code.md - Full markdown backup (easy to review)
        2. Real Python files in src/, tests/ directories (executable)
        
        Args:
            code_artifacts: Generated code content
            output_dir: Directory to write files to
            skip_tests: If True, skip test execution (still generates test files)
        """
        output_dir.mkdir(parents=True, exist_ok=True)
        language_key = code_artifacts.get("language", "python")
        language_profile = get_language_profile(language_key)
        
        if skip_tests:
            self.logger.info(f"⏭️  Test execution will be skipped (test files still generated)")
        
        # STEP 1: Write markdown file (KEEP original functionality)
        summary_file = output_dir / "generated_code.md"
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(code_artifacts["code_content"])
        self.logger.info(f"Markdown written to {summary_file}")
        
        # STEP 2: Parse and create real project files (NEW functionality)
        try:
            from src.tools.code_parser import CodeBlockParser
            from src.tools.file_writer import ProjectStructureWriter
            
            # Parse code blocks from markdown with language awareness
            parser = CodeBlockParser(language=language_key)
            code_blocks = parser.parse(code_artifacts["code_content"])
            
            if code_blocks:
                self.logger.info(f"Parsed {len(code_blocks)} code blocks")
                
                # Validate syntax
                valid_blocks, invalid_blocks = parser.validate_blocks(code_blocks)
                
                if invalid_blocks:
                    self.logger.warning(
                        f"WARNING: {len(invalid_blocks)} blocks have invalid syntax, skipping them"
                    )
                
                if valid_blocks:
                    # Write project structure with language awareness
                    writer = ProjectStructureWriter(output_dir, language=language_key)
                    stats = writer.write_project(valid_blocks)
                    
                    # Create README
                    writer.create_readme("Generated Project")
                    
                    # Log summary
                    self.logger.info(writer.get_summary())
                    self.logger.info(
                        f"Created {stats['total_files']} {language_profile.name} files in "
                        f"{stats['total_directories']} directories"
                    )
                else:
                    self.logger.warning("WARNING: No valid code blocks to write as files")
            else:
                self.logger.warning("WARNING: No code blocks found in generated content")
                
        except Exception as e:
            self.logger.error(f"ERROR: Failed to create project files: {e}")
            self.logger.info("Markdown file is still available as backup")
        
        self.logger.info(f"All outputs written to {output_dir}")

