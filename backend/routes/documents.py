# Document upload endpoint.
# This starter only accepts the upload and reports its filename.
# Later: validate file type/size, save safely, extract text and index chunks.

from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter(tags=["documents"])

@router.post("/documents")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported initially.")
    content = await file.read()
    return {"filename": file.filename, "bytes_received": len(content), "next_step": "PDF processing will be added."}
