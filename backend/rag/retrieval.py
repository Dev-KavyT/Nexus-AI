
from rag.embeddings import generate_query_embedding
from database.supabase_client import supabase


def retrieve_relevant_chunks(
    query: str,
    match_count: int = 5
):

    # Convert user question into embedding
    query_embedding = generate_query_embedding(query)

    # Search similar document chunks in Supabase
    response = supabase.rpc(
        "match_document_chunks",
        {
            "query_embedding": query_embedding,
            "match_count": match_count
        }
    ).execute()

    return response.data
