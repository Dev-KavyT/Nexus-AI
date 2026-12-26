
from rag.embeddings import generate_document_embedding
from database.supabase_client import supabase


def store_document_chunks(document_id: str, chunks: list[str]):

    chunk_records = []

    for index, chunk in enumerate(chunks):

        embedding = generate_document_embedding(chunk)

        chunk_record = {
            "document_id": document_id,
            "chunk_index": index,
            "content": chunk,
            "embedding": embedding
        }

        chunk_records.append(chunk_record)

    if chunk_records:
        response = supabase.table("document_chunks").insert(
            chunk_records
        ).execute()

        return response.data

    return []
