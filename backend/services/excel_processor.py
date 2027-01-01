
from io import BytesIO
from openpyxl import load_workbook


def extract_excel_text(file_bytes: bytes) -> str:
    workbook = load_workbook(
        BytesIO(file_bytes),
        read_only=True,
        data_only=True
    )

    extracted_data = []

    for sheet in workbook.worksheets:
        extracted_data.append(f"Sheet: {sheet.title}")

        for row in sheet.iter_rows(values_only=True):
            values = [
                str(value) if value is not None else ""
                for value in row
            ]

            if any(values):
                extracted_data.append(" | ".join(values))

    workbook.close()

    return "\n".join(extracted_data)
