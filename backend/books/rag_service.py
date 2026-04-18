import chromadb
from sentence_transformers import SentenceTransformer
from django.conf import settings
import os

class RAGService:
    def __init__(self):
        # Create a directory for the vector database inside your backend
        self.db_path = os.path.join(settings.BASE_DIR, "chroma_db")
        self.client = chromadb.PersistentClient(path=self.db_path)
        self.collection = self.client.get_or_create_collection("books_content")
        # Lightweight model that runs fast on a laptop
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def add_to_index(self, book_id, content, metadata):
        """Chunks text and adds it to the vector store."""
        # Simple chunking: splitting by sentences/length
        chunks = [content[i:i+500] for i in range(0, len(content), 400)] # 100 char overlap
        
        ids = [f"{book_id}_{i}" for i in range(len(chunks))]
        embeddings = self.model.encode(chunks).tolist()
        
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks,
            metadatas=[metadata for _ in chunks]
        )

    def query_books(self, question):
        """Performs similarity search."""
        query_vec = self.model.encode([question]).tolist()
        results = self.collection.query(
            query_embeddings=query_vec,
            n_results=3
        )
        return results['documents'][0]