import PyPDF2
from typing import List, Dict
import os
import logging
import re

logger = logging.getLogger(__name__)

class DocumentProcessor:
    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        """Initialize document processor with chunking parameters"""
        self.chunk_size = chunk_size
        self.overlap = overlap
        logger.info(f"DocumentProcessor initialized with chunk_size={chunk_size}, overlap={overlap}")

    def process_pdf(self, filepath: str) -> List[Dict]:
        """Extract text from PDF and split into chunks"""
        try:
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")

            # Extract text from PDF
            text = self.extract_text_from_pdf(filepath)

            if not text.strip():
                logger.warning(f"No text extracted from PDF: {filepath}")
                return []

            # Split text into chunks
            chunks = self.split_text_into_chunks(text)

            # Add metadata
            result = []
            for i, chunk in enumerate(chunks):
                result.append({
                    'text': chunk.strip(),
                    'source': os.path.basename(filepath),
                    'page': 0,  # Simplified - you can implement page tracking
                    'chunk_index': i
                })

            logger.info(f"Extracted {len(result)} chunks from PDF: {filepath}")
            return result

        except Exception as e:
            logger.error(f"Error processing PDF {filepath}: {str(e)}")
            raise

    def extract_text_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)

                for page_num, page in enumerate(pdf_reader.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                    logger.debug(f"Extracted text from page {page_num}/{total_pages}")

            # Clean text
            text = self.clean_text(text)
            return text

        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
            raise

    def split_text_into_chunks(self, text: str) -> List[str]:
        """Split text into overlapping chunks"""
        chunks = []

        # Clean text
        text = self.clean_text(text)

        # Split by sentences or paragraphs
        sentences = self.split_into_sentences(text)

        current_chunk = ""
        for sentence in sentences:
            if len(current_chunk) + len(sentence) <= self.chunk_size:
                current_chunk += sentence + " "
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                # Start new chunk with overlap
                current_chunk = self.get_overlap_text(current_chunk, self.overlap) + sentence + " "

        # Add last chunk
        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return chunks

    def split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences"""
        # Simple sentence splitting
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s for s in sentences if s.strip()]

    def get_overlap_text(self, text: str, overlap_size: int) -> str:
        """Get overlapping text from the end of a chunk"""
        words = text.split()
        if len(words) <= overlap_size:
            return text

        overlap_words = words[-overlap_size:]
        return " ".join(overlap_words) + " "

    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters
        text = re.sub(r'[^\w\s.,!?;:-]', '', text)
        # Remove multiple newlines
        text = re.sub(r'\n\s*\n', '\n', text)
        return text.strip()