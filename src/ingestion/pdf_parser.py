import logging
import pdfplumber

logger = logging.getLogger(__name__)

def parse_pdf(file_path: str):
    """Parse PDF and extract text chunks using pdfplumber."""
    chunks = []
    
    try:
        with pdfplumber.open(file_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                text = page.extract_text()
                
                if text and text.strip():
                    # Split into paragraphs/sentences for better chunking
                    paragraphs = [p.strip() for p in text.split('\n') if p.strip()]
                    
                    for para_text in paragraphs:
                        chunks.append({
                            "type": "NarrativeText",
                            "text": para_text,
                            "metadata": {
                                "page_number": page_num + 1,
                                "source": file_path
                            }
                        })
                
                # Also try to extract tables if present
                tables = page.extract_tables()
                if tables:
                    for table in tables:
                        table_text = "\n".join([" | ".join(str(cell) if cell else "" for cell in row) for row in table])
                        if table_text.strip():
                            chunks.append({
                                "type": "Table",
                                "text": table_text,
                                "metadata": {
                                    "page_number": page_num + 1,
                                    "source": file_path
                                }
                            })
    
    except Exception as e:
        logger.warning(f"pdfplumber parsing failed: {e}, attempting unstructured fallback")
        # Fallback to unstructured if pdfplumber fails
        try:
            from unstructured.partition.pdf import partition_pdf
            elements = partition_pdf(
                filename=file_path,
                extract_images_in_pdf=False,
                infer_table_structure=False,
                strategy="fast"
            )
            
            for el in elements:
                chunks.append({
                    "type": el.category,
                    "text": str(el),
                    "metadata": el.metadata.to_dict()
                })
        except Exception as fallback_error:
            logger.error(f"Both parsing methods failed: pdfplumber={e}, unstructured={fallback_error}")
            raise
    
    return chunks