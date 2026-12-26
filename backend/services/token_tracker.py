
import time

from database.supabase_client import supabase


def start_timer():
    return time.perf_counter()


def calculate_latency(start_time: float):

    end_time = time.perf_counter()

    latency = (end_time - start_time) * 1000

    return round(latency, 2)


def track_agent_run(
    agent_name: str,
    model_name: str,
    status: str,
    input_tokens: int = 0,
    output_tokens: int = 0,
    latency_ms: float = 0,
    conversation_id: str = None
):

    run_data = {
        "agent_name": agent_name,
        "model_name": model_name,
        "status": status,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "latency_ms": latency_ms
    }

    if conversation_id:
        run_data["conversation_id"] = conversation_id

    try:
        supabase.table("agent_runs").insert(
            run_data
        ).execute()

    except Exception as e:
        print(f"Analytics tracking failed: {e}")
