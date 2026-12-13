import fitz
from pathlib import Path


def load_pdf_pages(pdf_path):
    """
    Extract text page by page with page numbers.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    pages_data = []

    with fitz.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            if text.strip():

                pages_data.append({
                    "page": page_number,
                    "text": text
                })

    return pages_data


def load_pdf(pdf_path):
    """
    Extract complete PDF text.
    """

    pages = load_pdf_pages(pdf_path)

    extracted_text = []

    for page in pages:

        extracted_text.append(
            f"\n--- Page {page['page']} ---\n{page['text']}"
        )

    return "\n".join(extracted_text)


if __name__ == "__main__":

    pdf_folder = Path("data/pdfs")

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:

        print("No PDF found!")

    else:

        for pdf_file in pdf_files:

            print(f"\nReading: {pdf_file.name}")

            try:

                pages = load_pdf_pages(pdf_file)

                print("Total pages extracted:", len(pages))

                for page in pages[:2]:

                    print("\nPage:", page["page"])
                    print(page["text"][:500])

                print("\nPDF reading completed!")

            except Exception as error:

                print("Error:", error)