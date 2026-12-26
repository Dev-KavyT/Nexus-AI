
from fastapi import APIRouter, UploadFile, File, HTTPException
from database.supabase_client import supabase
from rag.ingestion import extract_pdf_text, clean_text
from rag.chunking import recursive_chunking
from database.chunk_store import store_document_chunks
import uuid

router = APIRouter()

BUCKET_NAME = "nexus-documents"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # Validate file type
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    try:
        # Extract PDF text
        extracted_text = extract_pdf_text(file_bytes)

        cleaned_text = clean_text(extracted_text)

        if not cleaned_text:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        # Generate unique file path
        file_id = str(uuid.uuid4())
        file_path = f"{file_id}.pdf"

        # Upload original PDF to Supabase Storage
        supabase.storage.from_(
            BUCKET_NAME
        ).upload(
            file_path,
            file_bytes,
            file_options={
                "content-type": "application/pdf"
            }
        )

        # Store document metadata in Supabase
        document_data = {
            "file_name": file.filename,
            "file_type": "pdf",
            "file_path": file_path,
            "upload_status": "processing"
        }

        db_response = supabase.table(
            "documents"
        ).insert(document_data).execute()

        document_id = db_response.data[0]["id"]

        # Split extracted text into chunks
        chunks = recursive_chunking(cleaned_text)

        # Generate embeddings and store chunks
        stored_chunks = store_document_chunks(
            document_id,
            chunks
        )

        # Update document upload status
        supabase.table("documents").update(
            {"upload_status": "completed"}
        ).eq("id", document_id).execute()

        return {
            "message": "Document uploaded and processed successfully",
            "document_id": document_id,
            "file_name": file.filename,
            "characters_extracted": len(cleaned_text),
            "total_chunks": len(stored_chunks),
            "upload_status": "completed"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )
