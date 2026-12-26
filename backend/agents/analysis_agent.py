
from services.llm_service import generate_response


def run_analysis_agent(
    query: str,
    context: str
):

    # Instructions for the analysis agent
    system_prompt = """
    You are NEXUS AI, an enterprise data and information analyst.

    Your job is to analyse the information provided and generate
    meaningful insights.

    Follow these rules:

    1. Analyse only the information provided.
    2. Identify important patterns and observations.
    3. Highlight strengths, weaknesses, opportunities and risks
       wherever relevant.
    4. Do not invent facts or numerical values.
    5. Clearly distinguish observations from assumptions.
    6. Provide actionable recommendations when possible.
    7. If the information is insufficient, mention the limitations.
    8. Structure your response using clear headings and bullet points.
    """

    # User's analysis request and supporting information
    user_prompt = f"""
    Information to Analyse:

    {context}

    Analysis Request:

    {query}

    Provide a detailed and structured analysis.
    """

    # Generate analysis using Groq
    response = generate_response(
        system_prompt,
        user_prompt,
        agent_name="analysis_agent"
    )
    analysis = response["answer"]

    return {
        "analysis": analysis
    }
