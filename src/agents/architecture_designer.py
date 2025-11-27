"""Architecture & Design Agent - Translates requirements into technical architecture."""

import logging
from typing import Dict, Optional
from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from src.utils.config import settings
from src.utils.logging_config import logger


class ArchitectureDesignerAgent:
    """
    Agent responsible for creating technical architecture from requirements.
    
    Capabilities:
    - Generate system component diagrams
    - Create data flow diagrams
    - Design API specifications
    - Select technology stack
    - Design database schemas
    """
    
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        """
        Initialize the Architecture Designer Agent.
        
        Args:
            llm: Optional LangChain LLM instance
        """
        self.logger = logging.getLogger(f"{__name__}.ArchitectureDesignerAgent")
        self.llm = llm or ChatOpenAI(
            model=settings.model_name,
            temperature=0.4,
            max_tokens=6000,
            openai_api_key=settings.openai_api_key
        )
        self.logger.info("Architecture Designer Agent initialized")
    
    def execute(self, requirements: str) -> Dict[str, any]:
        """
        Generate architecture from requirements.
        
        Args:
            requirements: Requirements document content
            
        Returns:
            Architecture dictionary with diagrams and specifications
        """
        self.logger.info("Starting architecture generation")
        
        try:
            architecture = self._generate_architecture(requirements)
            
            if self._validate_architecture(architecture):
                self.logger.info("Architecture generated successfully")
                return architecture
            else:
                self.logger.warning("Architecture validation failed, retrying...")
                architecture = self._generate_architecture(
                    requirements,
                    additional_context="Ensure all diagrams use valid Mermaid syntax"
                )
                return architecture
                
        except Exception as e:
            self.logger.error(f"Architecture generation failed: {e}")
            raise
    
    def _generate_architecture(
        self,
        requirements: str,
        additional_context: str = ""
    ) -> Dict[str, any]:
        """Generate architecture using LLM."""
        
        system_prompt = """You are an expert Software Architect with expertise in library management systems and modern software architecture.

Create comprehensive architecture documentation including:
1. Component Diagram (using Mermaid syntax)
2. Data Flow Diagrams (Mermaid)
3. Module Responsibilities
4. Technology Stack Selection with rationale
5. API Specifications (RESTful endpoints)
6. Database Schema Design (ER diagram in Mermaid)

Use Mermaid for all diagrams. Be specific about interfaces and data flows."""
        
        user_prompt = f"""Based on these requirements, create a complete technical architecture:

REQUIREMENTS:
{requirements}

{additional_context}

Generate architecture documentation with valid Mermaid diagrams."""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "architecture_document": response.content,
            "status": "generated"
        }
    
    def _validate_architecture(self, architecture: Dict[str, any]) -> bool:
        """Validate architecture completeness."""
        doc = architecture.get("architecture_document", "")
        
        required_elements = [
            "mermaid",
            "component",
            "database",
            "api"
        ]
        
        return all(elem.lower() in doc.lower() for elem in required_elements)
    
    def write_output(self, architecture: Dict[str, any], output_path: Path) -> None:
        """Write architecture to file."""
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(architecture["architecture_document"])
        
        self.logger.info(f"Architecture written to {output_path}")

