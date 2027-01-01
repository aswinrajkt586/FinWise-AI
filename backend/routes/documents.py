
from fastapi import APIRouter, UploadFile, File, HTTPException
from services.document import process_document

router = APIRouter(tags=["documents"])

ALLOWED_EXTENSIONS = {
    "pdf", "jpg", "jpeg", "png", "xlsx", "csv"
}


@router.post(
    "/documents",
    responses={
        400: {"description": "Unsupported file format or empty file."},
        422: {"description": "Document processing failed or no readable content found."}
    }
)
async def upload_document(file: UploadFile = File(...)):

    filename = file.filename or ""
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    try:
        extracted_text = process_document(filename, content)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable content found in the document."
            )

        return {
            "filename": filename,
            "characters_extracted": len(extracted_text),
            "extracted_text": extracted_text
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=422,
            detail=f"Unable to process document: {str(error)}"
        )
