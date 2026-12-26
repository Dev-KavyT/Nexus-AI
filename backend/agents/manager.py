import json

from services.llm_service import generate_response
from agents.rag_agent import run_rag_agent
from agents.research_agent import run_research_agent
from agents.analysis_agent import run_analysis_agent


def select_agents(query: str):

    system_prompt = """
    You are the Manager Agent of NEXUS AI.

    Your responsibility is to understand the user's request
    and select the appropriate specialist agents.

    Available agents:

    1. rag_agent:
       Use for questions about uploaded company documents.

    2. research_agent:
       Use for questions requiring current external information
       or web research.

    3. analysis_agent:
       Use for analysing, comparing, interpreting or evaluating
       information.

    A request can require multiple agents.

    Return ONLY a valid JSON object in this format:

    {
        "agents": ["rag_agent", "analysis_agent"],
        "reason": "Brief explanation of the routing decision"
    }

    Do not include any other text.
    """

    user_prompt = f"""
    User Request:
    {query}

    Select the appropriate agents for this request.
    """

    response = generate_response(
        system_prompt,
        user_prompt,
        agent_name="manager_agent"
    )

    result = json.loads(response["answer"])

    allowed_agents = {
        "rag_agent",
        "research_agent",
        "analysis_agent"
    }

    selected_agents = result.get("agents", [])

    selected_agents = [
        agent for agent in selected_agents
        if agent in allowed_agents
    ]

    if not selected_agents:
        raise ValueError("No valid agent was selected.")

    return {
        "agents": selected_agents,
        "reason": result.get("reason", "")
    }


def run_manager(query: str):

    # Decide which agents should handle the request
    routing = select_agents(query)

    results = {}
    analysis_context = ""

    # Run RAG Agent if selected
    if "rag_agent" in routing["agents"]:

        rag_result = run_rag_agent(query)

        results["rag_agent"] = rag_result

        analysis_context += (
            "Internal Document Findings:\n"
            + rag_result["answer"]
            + "\n\n"
        )

    # Run Research Agent if selected
    if "research_agent" in routing["agents"]:

        research_result = run_research_agent(query)

        results["research_agent"] = research_result

        analysis_context += (
            "Web Research Findings:\n"
            + research_result["answer"]
            + "\n\n"
        )

    # Run Analysis Agent if selected
    if "analysis_agent" in routing["agents"]:

        if not analysis_context:
            analysis_context = (
                "No additional document or web research was supplied. "
                "Analyse the user's request using only the information "
                "available in the request itself, and state limitations."
            )

        analysis_result = run_analysis_agent(
            query,
            analysis_context
        )

        results["analysis_agent"] = analysis_result

    return {
        "query": query,
        "routing_reason": routing["reason"],
        "agents_used": routing["agents"],
        "results": results
    }
