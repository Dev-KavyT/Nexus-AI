
from rag.retrieval import retrieve_relevant_chunks
from services.llm_service import generate_response


def run_rag_agent(query: str):

    # Retrieve relevant document chunks
    retrieved_chunks = retrieve_relevant_chunks(
        query,
        match_count=5
    )

    if not retrieved_chunks:
        return {
            "answer": "I could not find relevant information in the uploaded documents.",
            "sources": []
        }

    # Prepare context from retrieved chunks
    context = ""

    for chunk in retrieved_chunks:
        context += f"""
        Source Document ID: {chunk['document_id']}
        Chunk Index: {chunk['chunk_index']}
        Content: {chunk['content']}
        """

    # Instructions for the LLM
    system_prompt = """
    You are NEXUS AI, an enterprise document assistant.

    Answer the user's question using ONLY the information
    provided in the retrieved document context.

    Rules:
    1. Do not invent or assume information.
    2. If the answer is not present in the context, say so.
    3. Give clear and concise answers.
    4. Mention the source document ID and chunk index
       for the information used.
    """

    user_prompt = f"""
    Retrieved Document Context:
    {context}

    User Question:
    {query}

    Provide an accurate answer based on the context.
    """

    # Generate answer using Groq
    response = generate_response(
        system_prompt,
        user_prompt,
        agent_name="rag_agent"
    )

    answer = response["answer"]

    # Prepare source references
    sources = []

    for chunk in retrieved_chunks:
        sources.append({
            "document_id": chunk["document_id"],
            "chunk_index": chunk["chunk_index"],
            "similarity": chunk["similarity"]
        })

    return {
        "answer": answer,
        "sources": sources
    }
