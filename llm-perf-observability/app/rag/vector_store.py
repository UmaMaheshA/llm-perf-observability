"""Vector store wrapper (placeholder)."""

class VectorStore:
    def __init__(self):
        self._store = []

    def add(self, doc_id: str, vector):
        self._store.append((doc_id, vector))

    def search(self, query_vector, top_k: int = 5):
        return []
