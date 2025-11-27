"""LLM interface utilities."""

from typing import Optional, Dict, Any
import logging
from tenacity import retry, stop_after_attempt, wait_exponential

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from src.utils.config import settings

logger = logging.getLogger(__name__)


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
def call_llm(
    prompt: str,
    system: str = "",
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None
) -> str:
    """
    Standardized LLM API call with retry logic.
    
    Args:
        prompt: User prompt
        system: System message
        temperature: Temperature override
        max_tokens: Max tokens override
        
    Returns:
        LLM response content
    """
    llm = ChatOpenAI(
        model=settings.model_name,
        temperature=temperature or settings.temperature,
        max_tokens=max_tokens or settings.max_tokens,
        openai_api_key=settings.openai_api_key
    )
    
    messages = []
    if system:
        messages.append(SystemMessage(content=system))
    messages.append(HumanMessage(content=prompt))
    
    response = llm.invoke(messages)
    logger.info(f"LLM call successful - tokens: {len(response.content)}")
    
    return response.content


def parse_llm_response(response: str, format_type: str = "text") -> Any:
    """
    Parse LLM response into structured data.
    
    Args:
        response: Raw LLM response
        format_type: Expected format (text, json, markdown)
        
    Returns:
        Parsed response
    """
    if format_type == "text":
        return response
    elif format_type == "json":
        import json
        return json.loads(response)
    else:
        return response

