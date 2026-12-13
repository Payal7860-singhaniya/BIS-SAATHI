import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

sys.path.append(str(PROJECT_ROOT / "backend" / "services"))

from retriever import retrieve_relevant_documents
from llm_service import generate_answer


def ask_bis_saathi(question):

    print("\nSearching BIS documents...")

    results = retrieve_relevant_documents(question, top_k=3)

    if not results:
        return "Sorry, no relevant BIS information found."

    context = "\n\n".join(
        result["text"] for result in results
    )

    print("\nGenerating AI answer...")

    answer = generate_answer(question, context)

    # Get highest retrieval similarity score
    best_score = max(
        result["score"] for result in results
    )

    # Add similarity information
    answer += (
        f"\n\n### Retrieval Similarity Score:\n"
        f"{best_score:.4f}\n"
    )

    # Collect PDF sources and page numbers
    source_pages = []

    for result in results:

        source = result.get("source", "Unknown")
        page = result.get("page", "Unknown")

        source_info = f"{source} - Page {page}"

        if source_info not in source_pages:
            source_pages.append(source_info)

    # Add source information
    if source_pages:

        answer += "\n### Sources:\n"

        for source in source_pages:
            answer += f"- {source}\n"

    return answer


if __name__ == "__main__":

    print("\n================================")
    print("       WELCOME TO BIS SAATHI")
    print("================================")

    while True:

        question = input(
            "\nAsk your BIS question (type exit to stop): "
        )

        if question.lower().strip() == "exit":

            print("Thank you for using BIS SAATHI!")
            break

        answer = ask_bis_saathi(question)

        print("\nBIS SAATHI ANSWER:")
        print(answer)