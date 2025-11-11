import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Embedding model and dimension
EMBED_MODEL = "all-mpnet-base-v2"
EMBED_DIM = 768  # matches model

class FaissVectorStore:
    def __init__(self, index_path="./faiss.index", dim=EMBED_DIM):
        self.index_path = index_path
        self.dim = dim
        self.model = SentenceTransformer(EMBED_MODEL)
        self.ids = []
        # create or load index
        if os.path.exists(self.index_path):
            try:
                self.index = faiss.read_index(self.index_path)
                if os.path.exists(self.index_path + ".ids.npy"):
                    self.ids = list(np.load(self.index_path + ".ids.npy", allow_pickle=True))
            except Exception as e:
                print("Could not load index, creating new. Error:", e)
                self.index = faiss.IndexFlatIP(self.dim)
        else:
            self.index = faiss.IndexFlatIP(self.dim)

    def save(self):
        faiss.write_index(self.index, self.index_path)
        np.save(self.index_path + ".ids.npy", np.array(self.ids, dtype=object))

    def embed(self, texts):
        # returns normalized vectors for cosine search (IP on normalized vectors)
        vecs = self.model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
        return vecs

    def add(self, pid, text):
        v = self.embed([text])
        self.index.add(v)
        self.ids.append(pid)

    def search(self, query, k=5):
        qv = self.embed([query])
        D, I = self.index.search(qv, k)
        results = []
        for idx, score in zip(I[0], D[0]):
            if idx == -1:
                continue
            pid = self.ids[idx]
            results.append((pid, float(score)))
        return results
