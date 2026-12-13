from embeddings import generate_embeddings
from vector_store import search_vector_store


def retrieve_relevant_documents(question, top_k=3):

    if not question or not question.strip():
        print("Please enter a question!")
        return []

    print("\nSearching relevant BIS information...")

    # Generate embedding for user question
    query_embedding = generate_embeddings([question])

    if query_embedding is None:
        return []

    # Search vector database
    results = search_vector_store(
        query_embedding[0],
        top_k=top_k
    )

    return results


if __name__ == "__main__":

    question = input("Ask your BIS question: ")

    results = retrieve_relevant_documents(question)

    print("\nRelevant BIS Information:\n")

    if not results:
        print("No relevant information found.")

    for i, result in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Similarity Score:", round(result["score"], 4))
        print("Information:", result["text"])