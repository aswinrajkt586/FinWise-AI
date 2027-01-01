
import csv
from io import StringIO


def extract_csv_text(file_bytes: bytes) -> str:
    text = file_bytes.decode("utf-8-sig")

    reader = csv.reader(StringIO(text))

    rows = []

    for row in reader:
        if any(value.strip() for value in row):
            rows.append(" | ".join(row))

    return "\n".join(rows)
