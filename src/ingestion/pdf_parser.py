from unstructured.partition.pdf import partition_pdf

def parse_pdf(file_path: str):
    elements = partition_pdf(
        filename=file_path,
        extract_images_in_pdf=True,
        infer_table_structure=True,
        strategy="fast"
    )

    chunks = []

    for el in elements:
        chunks.append({
            "type": el.category,
            "text": str(el),
            "metadata": el.metadata.to_dict()
        })

    return chunks