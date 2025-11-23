"""
Web search tool wrapper using DuckDuckGo.
"""

from langchain.tools import Tool
from duckduckgo_search import DDGS

def get_search_tool():
    """
    Create and return a DuckDuckGo search tool for the agent.
    
    Returns:
        Tool: A LangChain tool for web searching.
    """
    try:
        def search_web(query: str) -> str:
            """Search the web using DuckDuckGo."""
            try:
                with DDGS() as ddgs:
                    results = list(ddgs.text(query, max_results=5))
                    if not results:
                        return "No results found."
                    
                    # Format results
                    formatted = []
                    for i, result in enumerate(results, 1):
                        formatted.append(
                            f"{i}. {result.get('title', 'No title')}\n"
                            f"   {result.get('body', 'No description')}\n"
                            f"   URL: {result.get('href', 'No URL')}"
                        )
                    return "\n\n".join(formatted)
            except Exception as e:
                return f"Search error: {str(e)}"
        
        # Wrap in a Tool with custom description
        search_tool = Tool(
            name="Market_Search",
            func=search_web,
            description=(
                "Useful for searching the web to find current market prices, "
                "competitor pricing, and product availability. "
                "Input should be a search query like 'Sony WH-1000XM5 price' or "
                "'Logitech MX Master 3S current market price'. "
                "Returns web search results with pricing information."
            )
        )
        
        return search_tool
    
    except Exception as e:
        raise Exception(f"Error initializing search tool: {str(e)}")
