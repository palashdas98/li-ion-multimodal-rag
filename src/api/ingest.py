from fastapi import UploadFile
import shutil
from src.ingestion.ingest_pipeline import ingest_pdf

def ingest(file: UploadFile):
    path = f"temp_{file.filename}"
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return ingest_pdf(path, file.filename)