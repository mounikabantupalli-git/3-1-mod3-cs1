from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import openai
import os
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class RAGEngine:
    def __init__(self):
        """Initialize RAG engine with embedding model and vector database"""
        try:
            # Initialize embedding model
            self.embedding_model = SentenceTransformer(
                os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')
            )

            # Initialize ChromaDB with persistent storage
            self.client = chromadb.Client(Settings(
                chroma_db_impl="duckdb+parquet",
                persist_directory="./chroma_db",
                anonymized_telemetry=False
            ))

            # Create or get collection
            self.collection = self.client.get_or_create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )

            # Initialize OpenAI with API key from environment
            self.openai_api_key = os.getenv('OPENAI_API_KEY')
            if self.openai_api_key:
                openai.api_key = self.openai_api_key
                logger.info("OpenAI API initialized")
            else:
                logger.warning("OpenAI API key not found. Using fallback responses.")

            logger.info("RAG Engine initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing RAG Engine: {str(e)}")
            raise

    def add_documents(self, chunks: List[Dict]):
        """Add document chunks to vector database"""
        try:
            if not chunks:
                logger.warning("No chunks to add")
                return

            # Prepare data
            ids = []
            documents = []
            metadatas = []

            for i, chunk in enumerate(chunks):
                doc_id = f"doc_{i}_{chunk.get('source', 'unknown')}"
                ids.append(doc_id)
                documents.append(chunk['text'])
                metadatas.append({
                    'source': chunk.get('source', 'unknown'),
                    'page': chunk.get('page', 0),
                    'chunk_index': i
                })

            # Generate embeddings
            logger.info(f"Generating embeddings for {len(documents)} chunks")
            embeddings = self.embedding_model.encode(documents).tolist()

            # Add to ChromaDB
            self.collection.add(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas
            )

            logger.info(f"Added {len(chunks)} document chunks to vector database")

        except Exception as e:
            logger.error(f"Error adding documents to vector database: {str(e)}")
            raise

    def retrieve_context(self, question: str, top_k: int = 3) -> str:
        """Retrieve relevant context for a question"""
        try:
            # Generate question embedding
            question_embedding = self.embedding_model.encode([question]).tolist()

            # Query ChromaDB
            results = self.collection.query(
                query_embeddings=question_embedding,
                n_results=min(top_k, self.collection.count())
            )

            # Combine retrieved contexts
            if results['documents'] and len(results['documents'][0]) > 0:
                context = "\n\n---\n\n".join(results['documents'][0])
                logger.info(f"Retrieved {len(results['documents'][0])} relevant chunks")
                return context
            else:
                logger.warning("No relevant documents found")
                return "No relevant documents found."

        except Exception as e:
            logger.error(f"Error retrieving context: {str(e)}")
            return "Error retrieving context."

    def generate_answer(self, question: str, context: str) -> str:
        """Generate answer using OpenAI or fallback"""
        try:
            if not context or context == "No relevant documents found.":
                return "I don't have enough information to answer this question. Please upload relevant documents."

            if context == "Error retrieving context.":
                return "There was an error retrieving context. Please try again."

            # Check if OpenAI API key is available
            if not self.openai_api_key:
                # Fallback response based on context
                return f"Based on the documents, I found relevant information. However, please set your OpenAI API key for detailed responses.\n\nRelevant context:\n{context[:500]}..."

            # Use OpenAI for answer generation
            prompt = f"""You are a helpful assistant that answers questions based on provided documents. 
Answer the following question using only the context provided. If the answer is not in the context, say "I don't have enough information to answer this question."

Context:
{context}

Question: {question}

Answer (be concise and accurate):"""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant for document Q&A."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250,
                temperature=0.3
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            return f"Error generating answer. Please check your OpenAI API key. Error: {str(e)}"

    def clear(self):
        """Clear all documents from the vector database"""
        try:
            # Delete all documents in the collection
            self.client.delete_collection("documents")
            # Recreate empty collection
            self.collection = self.client.create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )
            logger.info("Cleared all documents from vector database")
        except Exception as e:
            logger.error(f"Error clearing documents: {str(e)}")
            raise

    def get_document_count(self) -> int:
        """Get number of documents in the database"""
        try:
            return self.collection.count()
        except Exception as e:
            logger.error(f"Error getting document count: {str(e)}")
            return 0