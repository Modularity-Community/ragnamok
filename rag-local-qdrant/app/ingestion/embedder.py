from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL

class LocalEmbedder:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        
    def embed_text(self, text: str) -> list[float]:
        embedding = self.model.encode(text, normalize_embeddings=True)
        return embedding.tolist()
    
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(texts, normalize_embeddings=True)
        return embeddings.tolist()
    
    def get_dimension(self) -> int:
        sample_embedding = self.embed_text("sample_text")
        return len(sample_embedding)
