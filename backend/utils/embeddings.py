from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Union
import logging

logger = logging.getLogger(__name__)

class EmbeddingGenerator:
    """Utility class for generating embeddings"""

    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """Initialize embedding generator with a model"""
        try:
            self.model = SentenceTransformer(model_name)
            self.model_name = model_name
            logger.info(f"EmbeddingGenerator initialized with model: {model_name}")
        except Exception as e:
            logger.error(f"Error initializing embedding model: {str(e)}")
            raise

    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for a list of texts"""
        try:
            if not texts:
                return np.array([])

            embeddings = self.model.encode(texts, convert_to_numpy=True)
            logger.debug(f"Generated {len(embeddings)} embeddings")
            return embeddings

        except Exception as e:
            logger.error(f"Error generating embeddings: {str(e)}")
            raise

    def generate_query_embedding(self, query: str) -> np.ndarray:
        """Generate embedding for a single query"""
        try:
            embedding = self.model.encode([query], convert_to_numpy=True)[0]
            return embedding
        except Exception as e:
            logger.error(f"Error generating query embedding: {str(e)}")
            raise

    def get_embedding_dimension(self) -> int:
        """Get the dimension of the embeddings"""
        try:
            return self.model.get_sentence_embedding_dimension()
        except Exception as e:
            logger.error(f"Error getting embedding dimension: {str(e)}")
            return 384  # Default for all-MiniLM-L6-v2