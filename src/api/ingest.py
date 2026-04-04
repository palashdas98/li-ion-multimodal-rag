from fastapi import HTTPException, UploadFile
from pathlib import Path
import tempfile
import shutil
import logging
from src.ingestion.ingest_pipeline import ingest_pdf

logger = logging.getLogger(__name__)

def ingest(file: UploadFile):
    temp_file = None
    try:
        suffix = Path(file.filename).suffix or ".pdf"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            temp_file = Path(tmp.name)
            shutil.copyfileobj(file.file, tmp)

        logger.info(f"Received file: {file.filename}")
        result = ingest_pdf(str(temp_file), file.filename)
        logger.info(f"Ingestion successful: {result}")
        return result
    except ValueError as exc:
        logger.error(f"Ingest validation error: {exc}")
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        logger.error(f"Ingest error: {exc}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Ingest failed: {str(exc)}")
    finally:
        if temp_file and temp_file.exists():
            temp_file.unlink(missing_ok=True)
            logger.info(f"Cleaned up temp file: {temp_file}")