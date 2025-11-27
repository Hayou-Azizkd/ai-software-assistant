"""Requirements Engineer Agent - Transforms project briefs into structured requirements."""

import logging
from typing import Dict, List, Optional
from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from src.utils.config import settings
from src.utils.logging_config import logger


class RequirementsEngineerAgent:
    """
    Agent responsible for analyzing project briefs and generating structured requirements.

    Capabilities:
    - Extract functional and non-functional requirements
    - Generate use cases and user stories
    - Create domain models
    - Perform risk analysis
    """

    def __init__(self, llm: Optional[ChatOpenAI] = None):
        """
        Initialize the Requirements Engineer Agent.

        Args:
            llm: Optional LangChain LLM instance. If None, creates default.
        """
        self.logger = logging.getLogger(f"{__name__}.RequirementsEngineerAgent")
        self.llm = llm or ChatOpenAI(
            model=settings.model_name,
            temperature=0.3,  # Low for consistency
            max_tokens=4000,  # Reasonable limit for requirements
            openai_api_key=settings.openai_api_key,
        )
        self.logger.info("Requirements Engineer Agent initialized")

    def execute(self, project_brief: str) -> Dict[str, any]:
        """
        Main execution method - transforms project brief into requirements.

        Args:
            project_brief: Raw textual description of the project

        Returns:
            Dictionary containing:
                - functional_requirements: List of functional requirements
                - non_functional_requirements: List of NFRs
                - use_cases: List of use case descriptions
                - domain_model: Entity and relationship descriptions
                - risks: Identified risks and constraints
                - requirements_document: Full markdown document
        """
        self.logger.info("Starting requirements analysis")

        try:
            # Generate requirements
            requirements = self._generate_requirements(project_brief)

            # Validate completeness
            if self._validate_requirements(requirements):
                self.logger.info("Requirements generated and validated successfully")
                return requirements
            else:
                self.logger.warning("Initial requirements incomplete, retrying...")
                # Retry with additional context
                requirements = self._generate_requirements(
                    project_brief,
                    additional_context="Ensure all sections are complete and detailed",
                )
                return requirements

        except Exception as e:
            self.logger.error(f"Requirements generation failed: {e}")
            raise

    def _generate_requirements(
        self, project_brief: str, additional_context: str = ""
    ) -> Dict[str, any]:
        """
        Generate structured requirements using LLM.

        Args:
            project_brief: Project description
            additional_context: Additional instructions for retry attempts

        Returns:
            Dictionary containing requirements sections
        """
        system_prompt = """You are an expert Requirements Engineer with deep experience in software requirements analysis.
Your task is to analyze project briefs and create comprehensive, structured requirements documentation.

Generate the following sections:
1. Functional Requirements (15+ specific features)
2. Non-Functional Requirements (8+ covering security, performance, usability, availability)
3. Use Cases (10+ with actors and scenarios)
4. Domain Model (8+ entities with relationships)
5. Risk Analysis (potential constraints and challenges)

Be specific, measurable, and thorough. Use clear, professional language."""

        user_prompt = f"""Analyze this project brief and generate comprehensive requirements:

PROJECT BRIEF:
{project_brief}

{additional_context}

Provide output in structured format ready for documentation."""

        messages = [SystemMessage(content=system_prompt), HumanMessage(content=user_prompt)]

        response = self.llm.invoke(messages)

        # Parse and structure the response
        requirements = self._parse_llm_response(response.content, project_brief)

        return requirements

    def _parse_llm_response(self, response: str, original_brief: str) -> Dict[str, any]:
        """
        Parse LLM response into structured format.

        Args:
            response: Raw LLM output
            original_brief: Original project brief

        Returns:
            Structured requirements dictionary
        """
        # For now, return as markdown document
        # In production, would parse into structured data
        return {
            "requirements_document": response,
            "original_brief": original_brief,
            "status": "generated",
        }

    def _validate_requirements(self, requirements: Dict[str, any]) -> bool:
        """
        Validate that generated requirements are complete.

        Args:
            requirements: Generated requirements dictionary

        Returns:
            True if valid, False otherwise
        """
        # Basic validation - check that document exists and has content
        doc = requirements.get("requirements_document", "")

        required_sections = [
            "functional requirement",
            "non-functional requirement",
            "use case",
            "domain model",
        ]

        return all(section.lower() in doc.lower() for section in required_sections)

    def write_output(self, requirements: Dict[str, any], output_path: Path) -> None:
        """
        Write requirements to markdown file.

        Args:
            requirements: Requirements dictionary
            output_path: Path to output file
        """
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(requirements["requirements_document"])

        self.logger.info(f"Requirements written to {output_path}")
