
from services.pdf_processor import extract_pdf_text
from services.image_processor import extract_image_text
from services.excel_processor import extract_excel_text
from services.csv_processor import extract_csv_text


def process_document(filename: str, file_bytes: bytes) -> str:
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension == "pdf":
        return extract_pdf_text(file_bytes)

    elif extension in ("jpg", "jpeg", "png"):
        mime_type = "image/png" if extension == "png" else "image/jpeg"
        return extract_image_text(file_bytes, mime_type)

    elif extension == "xlsx":
        return extract_excel_text(file_bytes)

    elif extension == "csv":
        return extract_csv_text(file_bytes)

    else:
        raise ValueError(f"Unsupported file format: {extension}")
