
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Fixed Size Chunking
def fixed_size_chunking(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150
):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - chunk_overlap
    return chunks


# Recursive Chunking
def recursive_chunking(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150
):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_text(text)

    return chunks
