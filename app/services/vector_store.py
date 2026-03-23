import faiss
import numpy as np
import os
import pickle

DATA_PATH = "data"

def save_to_faiss(bot_id, chunks, embeddings):
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)

    vectors = np.array(embeddings).astype("float32")
    index.add(vectors)

    os.makedirs(DATA_PATH, exist_ok=True)

    faiss.write_index(index, f"{DATA_PATH}/{bot_id}.index")

    with open(f"{DATA_PATH}/{bot_id}.pkl", "wb") as f:
        pickle.dump(chunks, f)


def search_faiss(bot_id, query_embedding, k=5):
    index = faiss.read_index(f"{DATA_PATH}/{bot_id}.index")

    with open(f"{DATA_PATH}/{bot_id}.pkl", "rb") as f:
        chunks = pickle.load(f)

    query = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query, k)

    return [chunks[i] for i in indices[0] if i < len(chunks)]

import pickle
import os

def save_chunks(bot_id, chunks):
    os.makedirs("data", exist_ok=True)
    with open(f"data/{bot_id}.pkl", "wb") as f:
        pickle.dump(chunks, f)


def load_all_chunks(bot_id):
    with open(f"data/{bot_id}.pkl", "rb") as f:
        return pickle.load(f)