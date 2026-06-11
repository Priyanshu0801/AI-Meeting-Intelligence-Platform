import os
import pickle
import faiss

from sentence_transformers import SentenceTransformer

EMBEDDING_DIR = "embeddings"
os.makedirs(EMBEDDING_DIR, exist_ok=True)

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(transcript_path):
    with open(transcript_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Chunking
    chunks = [
        text[i:i+500]
        for i in range(0, len(text), 500)
    ]

    embeddings = model.encode(chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    filename = os.path.splitext(
        os.path.basename(transcript_path)
    )[0]

    faiss_path = os.path.join(
        EMBEDDING_DIR,
        f"{filename}.index"
    )

    chunk_path = os.path.join(
        EMBEDDING_DIR,
        f"{filename}.pkl"
    )

    faiss.write_index(index, faiss_path)

    with open(chunk_path, "wb") as f:
        pickle.dump(chunks, f)

    return faiss_path, chunk_path