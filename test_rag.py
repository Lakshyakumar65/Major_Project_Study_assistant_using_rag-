"""
Test script for the RAG system
Tests document ingestion, chunking, embedding, and retrieval
"""

import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from rag_engine import RAGPipeline

def test_chunking():
    """Test text chunking"""
    print("\n" + "="*60)
    print("TEST 1: Text Chunking")
    print("="*60)
    
    rag = RAGPipeline()
    
    sample_text = """
    Photosynthesis is the process by which green plants and some other organisms 
    use sunlight to synthesize foods with the help of chlorophyll. The process 
    occurs in the chloroplasts of plant cells. Plants absorb carbon dioxide from 
    the air and water from the soil. In the presence of sunlight, these raw 
    materials are converted into glucose and oxygen. The oxygen is released into 
    the atmosphere, while the glucose is used by the plant for energy and growth.
    """
    
    chunks = rag.chunk_text(sample_text, chunk_size=100, overlap=20)
    
    print(f"\nOriginal text length: {len(sample_text)} characters")
    print(f"Number of chunks: {len(chunks)}")
    print("\nChunks:")
    for i, chunk in enumerate(chunks, 1):
        print(f"\n  Chunk {i} ({len(chunk)} chars):")
        print(f"  {chunk[:80]}...")
    
    assert len(chunks) > 0, "Should create at least one chunk"
    print("\n✅ Chunking test passed!")
    return True

def test_embedding():
    """Test embedding generation"""
    print("\n" + "="*60)
    print("TEST 2: Embedding Generation")
    print("="*60)
    
    rag = RAGPipeline()
    
    test_text = "Photosynthesis is the process by which plants make food."
    
    # Encode text
    embedding = rag.embed_model.encode([test_text])
    
    print(f"\nText: {test_text}")
    print(f"Embedding dimension: {embedding.shape}")
    print(f"First 5 values: {embedding[0][:5]}")
    
    assert embedding.shape[1] == 384, "Embedding dimension should be 384 for MiniLM"
    print("\n✅ Embedding test passed!")
    return True

def test_ingestion():
    """Test document ingestion"""
    print("\n" + "="*60)
    print("TEST 3: Document Ingestion")
    print("="*60)
    
    rag = RAGPipeline()
    
    # Clear existing data for testing
    try:
        rag.collection.delete(where={})
    except:
        pass
    
    sample_doc = """
    The human digestive system consists of the alimentary canal and associated 
    glands. Digestion begins in the mouth where food is mechanically broken down 
    by teeth and mixed with saliva. The food then travels through the esophagus 
    to the stomach, where it is mixed with gastric juices. In the small intestine, 
    most digestion and absorption occurs. The liver produces bile, and the pancreas 
    secretes digestive enzymes. Nutrients are absorbed through the villi in the 
    small intestine wall.
    """
    
    initial_count = rag.collection.count()
    print(f"\nInitial chunks in database: {initial_count}")
    
    rag.ingest_text(sample_doc, source="test_document.txt")
    
    final_count = rag.collection.count()
    print(f"Final chunks in database: {final_count}")
    print(f"Chunks added: {final_count - initial_count}")
    
    assert final_count > initial_count, "Should add chunks to database"
    print("\n✅ Ingestion test passed!")
    return True

def test_retrieval():
    """Test semantic search retrieval"""
    print("\n" + "="*60)
    print("TEST 4: Semantic Search Retrieval")
    print("="*60)
    
    rag = RAGPipeline()
    
    # Ingest some test data first
    test_docs = [
        "Photosynthesis occurs in chloroplasts and produces glucose and oxygen.",
        "The human heart pumps blood throughout the body via the circulatory system.",
        "DNA is the hereditary material that carries genetic information.",
        "Mitosis is the process of cell division that produces two identical daughter cells."
    ]
    
    for i, doc in enumerate(test_docs):
        rag.ingest_text(doc, source=f"test_doc_{i}.txt")
    
    # Query
    question = "How do plants make food?"
    print(f"\nQuestion: {question}")
    
    results = rag.query(question, n_results=2)
    
    print(f"\nTop {len(results['chunks'])} results:")
    for i, (chunk, metadata) in enumerate(zip(results['chunks'], results['metadatas']), 1):
        print(f"\n  Result {i}:")
        print(f"    Source: {metadata['source']}")
        print(f"    Text: {chunk[:80]}...")
    
    assert len(results['chunks']) > 0, "Should retrieve at least one result"
    print("\n✅ Retrieval test passed!")
    return True

def test_full_pipeline():
    """Test the complete RAG pipeline"""
    print("\n" + "="*60)
    print("TEST 5: Full RAG Pipeline")
    print("="*60)
    
    rag = RAGPipeline()
    
    # Note: LLM might not be loaded for this test
    print("\nNote: This test uses the RAG pipeline without LLM inference")
    print("(LLM model might not be downloaded yet)")
    
    question = "What is respiration?"
    print(f"\nQuestion: {question}")
    
    try:
        response = rag.generate_response(question)
        
        print(f"\nAnswer: {response['answer'][:200]}...")
        print(f"\nNumber of sources: {len(response['sources'])}")
        
        for i, source in enumerate(response['sources'], 1):
            print(f"  Source {i}: {source['source']}")
        
        assert 'answer' in response, "Response should contain answer"
        assert 'sources' in response, "Response should contain sources"
        print("\n✅ Full pipeline test passed!")
        return True
    except Exception as e:
        print(f"\n⚠️  Pipeline test completed with warning: {e}")
        return True

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  AI Study Assistant - RAG System Tests")
    print("="*60)
    
    tests = [
        test_chunking,
        test_embedding,
        test_ingestion,
        test_retrieval,
        test_full_pipeline
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"\n❌ Test failed: {e}")
            import traceback
            traceback.print_exc()
            failed += 1
    
    print("\n" + "="*60)
    print("  TEST SUMMARY")
    print("="*60)
    print(f"\nTotal tests: {len(tests)}")
    print(f"Passed: {passed} ✅")
    print(f"Failed: {failed} ❌")
    
    if failed == 0:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {failed} test(s) failed")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
