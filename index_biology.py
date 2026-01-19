"""
Script to manually index the NCERT Biology content
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from rag_engine import rag

def index_biology():
    """Index NCERT Biology content"""
    print("="*60)
    print("Indexing NCERT Biology Content")
    print("="*60)
    
    ncert_path = os.path.join(os.path.dirname(__file__), "data", "ncert_biology.txt")
    
    if not os.path.exists(ncert_path):
        print(f"ERROR: File not found at {ncert_path}")
        return False
    
    print(f"\nReading file: {ncert_path}")
    
    try:
        with open(ncert_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        print(f"File size: {len(content)} characters")
        print("\nStarting ingestion...")
        
        rag.ingest_text(content, source="NCERT Biology Class 10")
        
        chunk_count = rag.collection.count()
        print(f"\nSUCCESS! Total chunks in database: {chunk_count}")
        print("="*60)
        
        # Test a query
        print("\nTesting retrieval...")
        results = rag.query("What is photosynthesis?", n_results=2)
        
        if results['chunks']:
            print(f"Retrieved {len(results['chunks'])} chunks")
            print(f"First chunk preview: {results['chunks'][0][:100]}...")
        else:
            print("WARNING: No chunks retrieved")
        
        return True
        
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = index_biology()
    if success:
        print("\nDone! Biology content is now indexed.")
        print("You can now ask questions in the chat interface.")
    else:
        print("\nFailed to index content. Check errors above.")
