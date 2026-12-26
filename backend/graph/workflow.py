
from langgraph.graph import StateGraph, START, END

from graph.state import NexusState

from agents.manager import select_agents
from agents.rag_agent import run_rag_agent
from agents.research_agent import run_research_agent
from agents.analysis_agent import run_analysis_agent


# --------------------------------
# 1. Manager Node
# --------------------------------

def manager_node(state: NexusState):

    routing = select_agents(state["query"])

    return {
        "selected_agents": routing["agents"],
        "routing_reason": routing["reason"],
        "status": "processing"
    }


# --------------------------------
# 2. RAG Node
# --------------------------------

def rag_node(state: NexusState):

    result = run_rag_agent(state["query"])

    return {
        "rag_results": result
    }


# --------------------------------
# 3. Research Node
# --------------------------------

def research_node(state: NexusState):

    result = run_research_agent(state["query"])

    return {
        "research_results": result
    }


# --------------------------------
# 4. Analysis Node
# --------------------------------

def analysis_node(state: NexusState):

    context = ""

    if "rag_results" in state:
        context += (
            "Internal Document Findings:\n"
            + state["rag_results"]["answer"]
            + "\n\n"
        )

    if "research_results" in state:
        context += (
            "Web Research Findings:\n"
            + state["research_results"]["answer"]
            + "\n\n"
        )

    if not context:
        context = "No additional context was provided."

    result = run_analysis_agent(
        state["query"],
        context
    )

    return {
        "analysis_results": result
    }


# --------------------------------
# 5. Final Node
# --------------------------------

def final_node(state: NexusState):

    final_answer = ""
    sources = []

    if "rag_results" in state:
        final_answer += (
            "DOCUMENT FINDINGS:\n"
            + state["rag_results"]["answer"]
            + "\n\n"
        )

        sources.extend(
            state["rag_results"].get("sources", [])
        )

    if "research_results" in state:
        final_answer += (
            "WEB RESEARCH FINDINGS:\n"
            + state["research_results"]["answer"]
            + "\n\n"
        )

        sources.extend(
            state["research_results"].get("sources", [])
        )

    if "analysis_results" in state:
        final_answer += (
            "ANALYSIS:\n"
            + state["analysis_results"]["analysis"]
        )

    return {
        "final_answer": final_answer.strip(),
        "sources": sources,
        "status": "completed"
    }


# --------------------------------
# 6. Routing Functions
# --------------------------------

def route_after_manager(state: NexusState):

    agents = state["selected_agents"]

    if "rag_agent" in agents:
        return "rag_node"

    if "research_agent" in agents:
        return "research_node"

    if "analysis_agent" in agents:
        return "analysis_node"

    return "final_node"


def route_after_rag(state: NexusState):

    agents = state["selected_agents"]

    if "research_agent" in agents:
        return "research_node"

    if "analysis_agent" in agents:
        return "analysis_node"

    return "final_node"


def route_after_research(state: NexusState):

    agents = state["selected_agents"]

    if "analysis_agent" in agents:
        return "analysis_node"

    return "final_node"


# --------------------------------
# 7. Build LangGraph Workflow
# --------------------------------

workflow = StateGraph(NexusState)

# Register nodes
workflow.add_node("manager_node", manager_node)
workflow.add_node("rag_node", rag_node)
workflow.add_node("research_node", research_node)
workflow.add_node("analysis_node", analysis_node)
workflow.add_node("final_node", final_node)

# Starting point
workflow.add_edge(START, "manager_node")

# Conditional routing from Manager
workflow.add_conditional_edges(
    "manager_node",
    route_after_manager
)

# Conditional routing after RAG
workflow.add_conditional_edges(
    "rag_node",
    route_after_rag
)

# Conditional routing after Research
workflow.add_conditional_edges(
    "research_node",
    route_after_research
)

# Analysis goes to final node
workflow.add_edge("analysis_node", "final_node")

# Final node ends the workflow
workflow.add_edge("final_node", END)

# Compile workflow
nexus_graph = workflow.compile()
