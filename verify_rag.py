from backend.rag_engine import rag
import os

def test_rag():
    print("Testing RAG Pipeline...")
    
    # 1. Ingest sample text
    sample_text = "The mitochondria is the powerhouse of the cell."
    print(f"Ingesting: '{sample_text}'")
    rag.ingest_text(sample_text, source="test_doc.txt")
    
    # 2. Query
    question = "What is the powerhouse of the cell?"
    print(f"Querying: '{question}'")
    result = rag.query(question, n_results=1)
    
    chunks = result['chunks']
    print(f"Retrieved chunks: {chunks}")
    
    if chunks and "mitochondria" in chunks[0]:
        print("SUCCESS: Retrieval worked correctly.")
    else:
        print("FAILURE: Retrieval did not find the correct chunk.")

    # 3. Check LLM loading (Expect warning if model missing)
    rag.load_llm()
    if rag.llm:
        print("LLM loaded successfully.")
    else:
        print("LLM not loaded (Expected if model.gguf is missing).")

if __name__ == "__main__":
    test_rag()
