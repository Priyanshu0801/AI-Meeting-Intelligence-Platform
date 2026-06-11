import faiss
import pickle

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def search_chunks(question, faiss_path, chunk_path, top_k=3):
    index = faiss.read_index(faiss_path)

    with open(chunk_path, "rb") as f:
        chunks = pickle.load(f)

    query_embedding = model.encode([question])

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        if idx < len(chunks):
            results.append(chunks[idx])

    return results