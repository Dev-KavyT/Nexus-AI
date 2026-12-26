
from database.supabase_client import supabase


def create_conversation(title: str):

    conversation_data = {
        "title": title
    }

    response = supabase.table(
        "conversations"
    ).insert(conversation_data).execute()

    return response.data[0]


def save_message(
    conversation_id: str,
    role: str,
    content: str
):

    message_data = {
        "conversation_id": conversation_id,
        "role": role,
        "content": content
    }

    response = supabase.table(
        "messages"
    ).insert(message_data).execute()

    return response.data[0]


def get_conversation_messages(conversation_id: str):

    response = supabase.table(
        "messages"
    ).select("*").eq(
        "conversation_id",
        conversation_id
    ).order(
        "created_at"
    ).execute()

    return response.data
