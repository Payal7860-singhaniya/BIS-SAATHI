import numpy as np
import json
from pathlib import Path

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Vector database directory
VECTOR_DB_PATH = PROJECT_ROOT / "vector_db"

EMBEDDINGS_PATH = VECTOR_DB_PATH / "embeddings.npy"
CHUNKS_PATH = VECTOR_DB_PATH / "chunks.json"
SOURCES_PATH = VECTOR_DB_PATH / "sources.json"
PAGES_PATH = VECTOR_DB_PATH / "pages.json"


def create_vector_store(text_chunks, embeddings, sources=None, pages=None):

    if not text_chunks or embeddings is None:
        print("No data available!")
        return

    embeddings = np.asarray(embeddings, dtype="float32")

    if len(text_chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count mismatch")

    if sources is None:
        sources = ["Unknown"] * len(text_chunks)

    if pages is None:
        pages = [0] * len(text_chunks)

    if len(sources) != len(text_chunks):
        raise ValueError("Chunks and sources count mismatch")

    if len(pages) != len(text_chunks):
        raise ValueError("Chunks and pages count mismatch")

    # Normalize embeddings
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    embeddings = embeddings / np.maximum(norms, 1e-12)

    VECTOR_DB_PATH.mkdir(parents=True, exist_ok=True)

    # Save embeddings
    np.save(EMBEDDINGS_PATH, embeddings)

    # Save text chunks
    with open(CHUNKS_PATH, "w", encoding="utf-8") as file:
        json.dump(text_chunks, file, ensure_ascii=False, indent=4)

    # Save PDF sources
    with open(SOURCES_PATH, "w", encoding="utf-8") as file:
        json.dump(sources, file, ensure_ascii=False, indent=4)

    # Save PDF page numbers
    with open(PAGES_PATH, "w", encoding="utf-8") as file:
        json.dump(pages, file, ensure_ascii=False, indent=4)

    print("Vector database created successfully!")
    print("Total vectors stored:", len(embeddings))


def search_vector_store(query_embedding, top_k=3):

    if not EMBEDDINGS_PATH.exists() or not CHUNKS_PATH.exists():
        print("Vector database not found!")
        return []

    embeddings = np.load(EMBEDDINGS_PATH)

    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        text_chunks = json.load(file)

    with open(SOURCES_PATH, "r", encoding="utf-8") as file:
        sources = json.load(file)

    with open(PAGES_PATH, "r", encoding="utf-8") as file:
        pages = json.load(file)

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    ).reshape(1, -1)

    if query_embedding.shape[1] != embeddings.shape[1]:
        raise ValueError("Query embedding dimension mismatch")

    norm = np.linalg.norm(query_embedding)

    if norm == 0:
        raise ValueError("Query embedding cannot be zero")

    query_embedding = query_embedding / norm

    scores = np.dot(embeddings, query_embedding.T).flatten()

    top_indices = np.argsort(scores)[::-1][:min(top_k, len(scores))]

    results = []

    for idx in top_indices:

        results.append({
            "text": text_chunks[idx],
            "score": float(scores[idx]),
            "source": sources[idx],
            "page": pages[idx]
        })

    return results