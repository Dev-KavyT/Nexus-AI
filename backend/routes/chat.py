
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database.supabase_client import supabase
from graph.workflow import nexus_graph
from services.conversation_service import (
    create_conversation,
    save_message,
    get_conversation_messages
)


router = APIRouter()


class ChatRequest(BaseModel):
    query: str
    conversation_id: str | None = None


@router.post("/")
def chat(request: ChatRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Start a new conversation if no ID is provided
        if request.conversation_id:
            conversation_id = request.conversation_id

            # Verify that the conversation exists
            conversation = supabase.table(
                "conversations"
            ).select("id").eq(
                "id", conversation_id
            ).limit(1).execute()

            if not conversation.data:
                raise HTTPException(
                    status_code=404,
                    detail="Conversation not found"
                )

        else:
            conversation = create_conversation(
                request.query[:100]
            )

            conversation_id = conversation["id"]

        # Save user's message
        save_message(
            conversation_id,
            "user",
            request.query
        )

        # Execute LangGraph workflow
        result = nexus_graph.invoke({
            "query": request.query
        })

        answer = result.get("final_answer", "")

        # Save AI response
        save_message(
            conversation_id,
            "assistant",
            answer
        )

        # Fetch conversation history
        messages = get_conversation_messages(
            conversation_id
        )

        return {
            "conversation_id": conversation_id,
            "query": request.query,
            "answer": answer,
            "sources": result.get("sources", []),
            "agents_used": result.get("selected_agents", []),
            "routing_reason": result.get("routing_reason", ""),
            "status": result.get("status", "completed"),
            "messages": messages
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to process request: {str(e)}"
        )
