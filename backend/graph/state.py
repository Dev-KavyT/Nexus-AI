
from typing import TypedDict, List, Dict, Any


class NexusState(TypedDict, total=False):

    query: str

    selected_agents: List[str]
    routing_reason: str

    rag_results: Dict[str, Any]
    research_results: Dict[str, Any]
    analysis_results: Dict[str, Any]

    final_answer: str
    sources: List[Dict[str, Any]]

    status: str
