import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from document_loader import load_pdf_pages
from text_splitter import split_text
from embeddings import generate_embeddings
from vector_store import create_vector_store


def build_database():

    project_root = Path(__file__).resolve().parents[2]
    pdf_folder = project_root / "data" / "pdfs"

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found!")
        return

    all_chunks = []
    all_sources = []
    all_pages = []

    print("Starting document processing...")

    for pdf_file in pdf_files:

        print("\nLoading:", pdf_file.name)

        pages_data = load_pdf_pages(pdf_file)

        for page_data in pages_data:

            page_number = page_data["page"]
            page_text = page_data["text"]

            chunks = split_text(page_text)

            all_chunks.extend(chunks)

            all_sources.extend([pdf_file.name] * len(chunks))

            all_pages.extend([page_number] * len(chunks))

        print("Pages processed:", len(pages_data))

    if not all_chunks:
        print("No text chunks generated!")
        return

    print("\nTotal chunks:", len(all_chunks))

    print("\nGenerating embeddings...")

    embeddings = generate_embeddings(all_chunks)

    if embeddings is None:
        print("Embedding generation failed!")
        return

    print("\nCreating vector database...")

    create_vector_store(
        all_chunks,
        embeddings,
        all_sources,
        all_pages
    )

    print("\nSUCCESS! BIS SAATHI vector database is ready!")


if __name__ == "__main__":
    build_database()