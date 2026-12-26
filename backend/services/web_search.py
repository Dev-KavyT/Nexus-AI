
from tavily import TavilyClient
from config import TAVILY_API_KEY


client = TavilyClient(
    api_key=TAVILY_API_KEY
)


def search_web(query: str, max_results: int = 5):

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=max_results
    )

    return response.get("results", [])
