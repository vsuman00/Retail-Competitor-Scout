"""
LLM initialization for the NeoStats Retail Competitor Scout.
"""

from langchain_openai import ChatOpenAI
from config.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, DEFAULT_MODEL, TEMPERATURE, MAX_TOKENS

def get_llm(model_name=None, temperature=None):
    """
    Initialize and return a ChatOpenAI instance configured for OpenRouter.
    
    Args:
        model_name (str, optional): Model to use. Defaults to config.DEFAULT_MODEL.
        temperature (float, optional): Temperature for response generation. Defaults to config.TEMPERATURE.
    
    Returns:
        ChatOpenAI: Initialized language model instance configured for OpenRouter.
    
    Raises:
        ValueError: If OPENROUTER_API_KEY is not set.
    """
    if not OPENROUTER_API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY not found. Please set it in your .env file."
        )
    
    return ChatOpenAI(
        model=model_name or DEFAULT_MODEL,
        temperature=temperature or TEMPERATURE,
        max_tokens=MAX_TOKENS,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        default_headers={
            "HTTP-Referer": "https://github.com/neostat-retail-scout",
            "X-Title": "NeoStats Retail Competitor Scout"
        }
    )
