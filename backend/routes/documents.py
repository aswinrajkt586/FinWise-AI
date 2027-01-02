
from fastapi import APIRouter, UploadFile, File, HTTPException, Form

from services.document import process_document
from services.rag import add_document_to_index


router = APIRouter(tags=["documents"])

ALLOWED_EXTENSIONS = {
    "pdf", "jpg", "jpeg", "png", "xlsx", "csv"
}


@router.post(
    "/documents",
    responses={
        400: {"description": "Unsupported file format or empty file."},
        422: {"description": "Document processing or indexing failed."}
    }
)
async def upload_document(
    file: UploadFile = File(...),
    conversation_id: int = Form(...)
):

    filename = file.filename or ""
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format."
        )

    if conversation_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid conversation ID."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    try:
        # Extract document content
        extracted_text = process_document(filename, content)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable content found in the document."
            )

        # Store extracted content in FAISS
        chunks_added = add_document_to_index(
            conversation_id=conversation_id,
            filename=filename,
            text=extracted_text
        )

        return {
            "filename": filename,
            "conversation_id": conversation_id,
            "characters_extracted": len(extracted_text),
            "chunks_indexed": chunks_added,
            "message": "Document processed and indexed successfully.",
            "extracted_text": extracted_text
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=422,
            detail=f"Unable to process or index document: {str(error)}"
        )
