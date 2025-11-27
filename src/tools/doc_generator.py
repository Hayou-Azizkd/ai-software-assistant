"""Documentation generation utilities."""

from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


def format_markdown(sections: Dict[str, str]) -> str:
    """
    Format sections into standardized markdown document.
    
    Args:
        sections: Dictionary of section_name: content
        
    Returns:
        Formatted markdown string
    """
    lines = []
    for title, content in sections.items():
        lines.append(f"## {title}\n")
        lines.append(f"{content}\n")
    return "\n".join(lines)


def generate_mermaid(
    diagram_type: str,
    components: List[str],
    relationships: List[tuple]
) -> str:
    """
    Generate Mermaid diagram syntax.
    
    Args:
        diagram_type: Type of diagram (graph, flowchart, etc.)
        components: List of component names
        relationships: List of (from, to, label) tuples
        
    Returns:
        Mermaid diagram syntax
    """
    lines = [f"```mermaid", f"{diagram_type}"]
    
    for comp in components:
        lines.append(f"    {comp}")
    
    for from_node, to_node, label in relationships:
        lines.append(f"    {from_node} --> |{label}| {to_node}")
    
    lines.append("```")
    return "\n".join(lines)


def create_table_of_contents(markdown: str) -> str:
    """Generate table of contents from markdown headers."""
    lines = markdown.split("\n")
    toc_lines = ["## Table of Contents\n"]
    
    for line in lines:
        if line.startswith("##"):
            level = line.count("#") - 2
            title = line.strip("#").strip()
            indent = "  " * level
            anchor = title.lower().replace(" ", "-")
            toc_lines.append(f"{indent}- [{title}](#{anchor})")
    
    return "\n".join(toc_lines)

