
from fastapi import APIRouter, HTTPException

from database.supabase_client import supabase


router = APIRouter()


@router.get("/")
def get_analytics():

    try:
        # Fetch conversations
        conversations = supabase.table(
            "conversations"
        ).select("id").execute()

        # Fetch messages
        messages = supabase.table(
            "messages"
        ).select("id").execute()

        # Fetch agent execution records
        agent_runs = supabase.table(
            "agent_runs"
        ).select(
            "agent_name, model_name, status, input_tokens, "
            "output_tokens, latency_ms"
        ).execute()

        runs = agent_runs.data

        # Calculate total token consumption
        total_input_tokens = sum(
            run.get("input_tokens") or 0
            for run in runs
        )

        total_output_tokens = sum(
            run.get("output_tokens") or 0
            for run in runs
        )

        # Calculate average execution latency
        latencies = [
            run["latency_ms"]
            for run in runs
            if run.get("latency_ms") is not None
        ]

        average_latency = (
            sum(latencies) / len(latencies)
            if latencies else 0
        )

        # Count executions by agent
        agent_usage = {}

        for run in runs:
            agent_name = run.get("agent_name", "unknown")

            agent_usage[agent_name] = (
                agent_usage.get(agent_name, 0) + 1
            )

        # Count successful and failed executions
        successful_runs = sum(
            1 for run in runs
            if run.get("status") == "success"
        )

        failed_runs = sum(
            1 for run in runs
            if run.get("status") == "failed"
        )

        return {
            "total_conversations": len(conversations.data),
            "total_messages": len(messages.data),
            "total_agent_runs": len(runs),

            "agent_usage": agent_usage,

            "token_usage": {
                "input_tokens": total_input_tokens,
                "output_tokens": total_output_tokens,
                "total_tokens": (
                    total_input_tokens + total_output_tokens
                )
            },

            "average_latency_ms": round(average_latency, 2),

            "execution_status": {
                "successful": successful_runs,
                "failed": failed_runs
            }
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to fetch analytics: {str(e)}"
        )
