import numpy as np
import faiss
from sentence_transformers import SentenceTransformer


class KnowledgeBase:

    def __init__(self, data: list[tuple[str, str]], **kwargs):
        self.vector_store = None
        self.data = data
        self.embeddings_model_name = kwargs.get("embeddings_model_name", "all-MiniLM-L6-v2")
        self.query_threshold = kwargs.get("query_threshold", 0.5)
        self.embeddings_model = SentenceTransformer(self.embeddings_model_name)
        
    def _embed_documents(self, values: list[str]) -> np.ndarray:
        embeddings = self.embeddings_model.encode(values)
        return np.array(embeddings).astype("float32")

    def initialize_vector_store(self) -> None:
        embeddings = self._embed_documents([k for k,_ in self.data])
        d = embeddings.shape[1]
        self.vector_store = faiss.IndexFlatIP(d)
        self.vector_store.add(embeddings)

    def search_vector_store(self, query: str, k: int = 1) -> list[tuple[str, str]]:
        query_embedding = self._embed_documents([query])
        distances, indices = self.vector_store.search(query_embedding, k)
        print(f"Distances are: {distances[0][0]}")
        print(f"Query threshold is: {self.query_threshold}")
        print(f"Indices are: {indices[0]}")
        if distances[0][0] < self.query_threshold:
            return ()
        return [self.data[i] for i in indices[0]]
        