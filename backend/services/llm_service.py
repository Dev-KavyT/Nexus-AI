
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from services.token_tracker import (
    track_agent_run,
    start_timer,
    calculate_latency
)


client = Groq(
    api_key=GROQ_API_KEY
)


def generate_response(
    system_prompt: str,
    user_prompt: str,
    agent_name: str = "unknown"
):

    start_time = start_timer()

    try:
        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.2
        )

        answer = response.choices[0].message.content

        usage = response.usage

        input_tokens = usage.prompt_tokens if usage else 0
        output_tokens = usage.completion_tokens if usage else 0

        latency = calculate_latency(start_time)

        track_agent_run(
            agent_name=agent_name,
            model_name=GROQ_MODEL,
            status="success",
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            latency_ms=latency
        )

        return {
            "answer": answer,
            "token_usage": {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens
            }
        }

    except Exception:
        latency = calculate_latency(start_time)

        track_agent_run(
            agent_name=agent_name,
            model_name=GROQ_MODEL,
            status="failed",
            latency_ms=latency
        )

        raise
