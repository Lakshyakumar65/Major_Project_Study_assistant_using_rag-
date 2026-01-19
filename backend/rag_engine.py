import os
import re
from typing import List, Dict
from sentence_transformers import SentenceTransformer
try:
    from llama_cpp import Llama
    LLAMA_CPP_AVAILABLE = True
except ImportError:
    LLAMA_CPP_AVAILABLE = False
    print("WARNING: llama-cpp-python not available. System will work without LLM inference.")
from database import get_collection
import uuid

# Configuration
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
# NOTE: The user needs to place the model in the models/ directory
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../models/model.gguf") 

class RAGPipeline:
    def __init__(self):
        print("Loading embedding model...")
        self.embed_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
        self.collection = get_collection()
        self.llm = None
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove leading/trailing whitespace
        text = text.strip()
        # Normalize line breaks
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        return text
        
    def load_llm(self):
        if self.llm is None:
            if not LLAMA_CPP_AVAILABLE:
                print("WARNING: llama-cpp-python not installed. LLM features disabled.")
                return
                
            if os.path.exists(MODEL_PATH):
                print(f"Loading LLM from {MODEL_PATH}...")
                # Adjust n_ctx (context window) and n_gpu_layers as needed
                self.llm = Llama(model_path=MODEL_PATH, n_ctx=2048, verbose=False)
            else:
                print(f"Warning: Model not found at {MODEL_PATH}. LLM features will be disabled.")

    def chunk_text(self, text: str, chunk_size: int = 300, overlap: int = 50) -> List[str]:
        """Chunk text with semantic awareness, trying to break at sentence boundaries"""
        # Clean the text first
        text = self.clean_text(text)
        
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            # Calculate initial end position
            end = min(start + chunk_size, text_length)
            
            # If we're not at the end of the text, try to find a good breaking point
            if end < text_length:
                # Look for sentence endings (., !, ?) within a reasonable range
                search_start = max(start + chunk_size - 50, start)
                search_end = min(end + 50, text_length)
                search_text = text[search_start:search_end]
                
                # Find the last sentence ending
                sentence_endings = [m.end() for m in re.finditer(r'[.!?]\s+', search_text)]
                if sentence_endings:
                    # Adjust end to the last sentence boundary
                    end = search_start + sentence_endings[-1]
            
            chunk = text[start:end].strip()
            if chunk:  # Only add non-empty chunks
                chunks.append(chunk)
            
            # Move start position with overlap, ensuring we always move forward
            next_start = max(start + 1, end - overlap)
            
            # Break if we're not making progress
            if next_start <= start:
                break
                
            start = next_start
                
        return chunks

    def ingest_text(self, text: str, source: str):
        """Ingest text by chunking, embedding, and storing in vector database"""
        # Clean text before chunking
        cleaned_text = self.clean_text(text)
        chunks = self.chunk_text(cleaned_text)
        
        if not chunks:
            print(f"No chunks created from {source}")
            return
        
        # Generate embeddings for all chunks
        embeddings = self.embed_model.encode(chunks, show_progress_bar=False).tolist()
        
        # Create unique IDs and metadata
        ids = [str(uuid.uuid4()) for _ in range(len(chunks))]
        metadatas = [{"source": source, "chunk_index": i, "chunk_length": len(chunk)} for i, chunk in enumerate(chunks)]
        
        # Store in ChromaDB
        self.collection.add(
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Ingested {len(chunks)} chunks from {source}")

    def query(self, question: str, n_results: int = 3) -> Dict:
        """Query the vector database for relevant chunks"""
        query_embedding = self.embed_model.encode([question], show_progress_bar=False).tolist()
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        retrieved_chunks = results['documents'][0] if results['documents'] else []
        retrieved_metadatas = results['metadatas'][0] if results['metadatas'] else []
        retrieved_distances = results['distances'][0] if 'distances' in results and results['distances'] else []
        
        return {
            "chunks": retrieved_chunks,
            "metadatas": retrieved_metadatas,
            "distances": retrieved_distances
        }

    def generate_response(self, question: str) -> Dict:
        """Generate response using RAG pipeline"""
        # Retrieve context
        retrieval_result = self.query(question, n_results=4)  # Get more chunks for better context
        context_chunks = retrieval_result["chunks"]
        metadatas = retrieval_result["metadatas"]
        
        if not context_chunks:
            return {
                "answer": "I couldn't find any relevant information in the database to answer your question. Please try uploading relevant study materials or asking about biology topics.",
                "sources": []
            }
        
        # Combine context chunks
        context_str = "\n\n".join([f"[Context {i+1}]: {chunk}" for i, chunk in enumerate(context_chunks)])
        
        # Create prompt for LLM
        prompt = f"""You are a helpful study assistant for students. Use the following context from study materials to answer the student's question accurately and clearly.

Context:
{context_str}

Question: {question}

Instructions:
- Answer based on the context provided
- If the context doesn't contain enough information, say so
- Be clear and educational in your response
- Use simple language appropriate for students

Answer:"""

        # Generate response with LLM if available
        if self.llm:
            try:
                output = self.llm(
                    prompt, 
                    max_tokens=512, 
                    stop=["Question:", "\n\nQuestion:", "Context:"], 
                    echo=False,
                    temperature=0.7
                )
                answer = output['choices'][0]['text'].strip()
            except Exception as e:
                print(f"LLM generation error: {e}")
                answer = "Error generating response. Using fallback mode.\n\n" + context_chunks[0]
        else:
            # Fallback: return the most relevant chunk
            answer = f"LLM not loaded. Here's the most relevant information I found:\n\n{context_chunks[0]}"
        
        return {
            "answer": answer,
            "sources": metadatas
        }

# Global instance
rag = RAGPipeline()
