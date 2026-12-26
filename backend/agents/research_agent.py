
from services.web_search import search_web
from services.llm_service import generate_response


def run_research_agent(query: str):

    # Search the web
    search_results = search_web(
        query,
        max_results=5
    )

    if not search_results:
        return {
            "answer": "No relevant web results were found.",
            "sources": []
        }

    # Prepare context from search results
    context = ""

    for result in search_results:
        context += f"""
        Title: {result.get('title', '')}
        URL: {result.get('url', '')}
        Content: {result.get('content', '')}
        """

    # Instructions for Groq
    system_prompt = """
    You are NEXUS AI, an intelligent research assistant.

    Answer the user's question using the provided web search results.

    Rules:
    1. Do not invent facts.
    2. Use relevant information from the search results.
    3. If information is insufficient, clearly mention it.
    4. Provide a clear and structured answer.
    5. Include source URLs wherever relevant.
    """

    user_prompt = f"""
    Web Search Results:
    {context}

    User Question:
    {query}

    Prepare a research-based answer.
    """

    # Generate answer using Groq
    response = generate_response(
        system_prompt,
        user_prompt,
        agent_name="research_agent"
    )

    answer = response["answer"]

    # Extract source references
    sources = []

    for result in search_results:
        sources.append({
            "title": result.get("title", ""),
            "url": result.get("url", ""),
            "score": result.get("score", 0)
        })

    return {
        "answer": answer,
        "sources": sources
    }
