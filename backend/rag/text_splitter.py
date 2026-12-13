import re
import sys
from pathlib import Path
from document_loader import load_pdf

# Fix Windows terminal encoding issue
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def split_text(text, chunk_size=500, chunk_overlap=50):

    if not text or not text.strip():
        return []

    if chunk_overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    words = text.split()
    chunks = []

    current_chunk = []
    current_length = 0

    for word in words:

        word_length = len(word) + 1

        if current_length + word_length > chunk_size and current_chunk:

            chunks.append(" ".join(current_chunk))

            overlap_words = []
            overlap_length = 0

            for w in reversed(current_chunk):

                if overlap_length + len(w) + 1 > chunk_overlap:
                    break

                overlap_words.insert(0, w)
                overlap_length += len(w) + 1

            current_chunk = overlap_words
            current_length = overlap_length

        current_chunk.append(word)
        current_length += word_length

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


def process_pdfs():

    project_root = Path(__file__).resolve().parents[2]

    pdf_folder = project_root / "data" / "pdfs"

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found!")
        return

    for pdf_file in pdf_files:

        print("\nProcessing:", pdf_file.name)

        try:
            text = load_pdf(pdf_file)

            chunks = split_text(text)

            print("Total Chunks:", len(chunks))

            for i, chunk in enumerate(chunks):
                print(f"\n--- Chunk {i + 1} ---")
                print(chunk[:300])

        except Exception as e:
            print("Error:", e)

    print("\nText splitting completed!")


if __name__ == "__main__":
    process_pdfs()