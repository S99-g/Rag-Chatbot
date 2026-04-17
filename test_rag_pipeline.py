#!/usr/bin/env python3
"""
Test script for the multi-lingual RAG pipeline.
"""
import sys
import os
import logging
from pathlib import Path

# Add backend to path
sys.path.append('backend')

from backend.core.rag_pipeline import rag_pipeline
from backend.core.config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_pipeline_setup():
    """Test if the pipeline is properly configured."""
    print("\n" + "="*60)
    print("TEST 1: Pipeline Setup")
    print("="*60)
    
    # Check configuration
    print(f"🔧 LLM Provider: {settings.LLM_API_TYPE}")
    print(f"🤖 LLM Model: {settings.LLM_MODEL}")
    print(f"🧠 Embedding Model: {settings.EMBED_MODEL}")
    print(f"📁 PDF Folder: {settings.PDF_FOLDER}")
    print(f"🗄️ ChromaDB Directory: {settings.CHROMA_DIR}")
    print(f"🔤 OCR Languages: {settings.OCR_LANGUAGES}")
    
    # Check if API key is configured
    if not settings.LLM_API_KEY:
        print("❌ LLM_API_KEY not configured!")
        print("📖 Please set your API key in .env file or environment variable.")
        return False
    
    print("✅ Configuration looks good!")
    return True


def test_pdf_processing():
    """Test PDF processing with OCR."""
    print("\n" + "="*60)
    print("TEST 2: PDF Processing with OCR")
    print("="*60)
    
    # Check if PDFs folder exists
    pdf_folder = Path(settings.PDF_FOLDER)
    if not pdf_folder.exists():
        print(f"❌ PDF folder not found: {settings.PDF_FOLDER}")
        print("📁 Please create the folder and add some PDF files.")
        return False
    
    # Find PDF files
    pdf_files = list(pdf_folder.glob("*.pdf"))
    if not pdf_files:
        print(f"❌ No PDF files found in {settings.PDF_FOLDER}")
        print("📄 Please add some PDF files to test with.")
        return False
    
    print(f"📄 Found {len(pdf_files)} PDF files")
    
    # Test processing the first PDF
    test_pdf = pdf_files[0]
    print(f"🔄 Processing: {test_pdf.name}")
    
    try:
        result = rag_pipeline.process_pdf_for_ingestion(str(test_pdf))
        
        print(f"✅ Processing successful!")
        print(f"   • Total pages: {result.total_pages}")
        print(f"   • Content blocks: {len(result.content_blocks)}")
        print(f"   • Text blocks: {result.processing_stats.get('text_blocks', 0)}")
        print(f"   • OCR blocks: {result.processing_stats.get('ocr_blocks', 0)}")
        print(f"   • Language distribution: {result.processing_stats.get('language_distribution', {})}")
        
        # Show sample content
        if result.content_blocks:
            sample = result.content_blocks[0]
            print(f"\n📝 Sample content:")
            print(f"   • Type: {sample.source_type}")
            print(f"   • Language: {sample.language_code}")
            print(f"   • Confidence: {sample.confidence_score:.2f}")
            print(f"   • Text: {sample.text[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ PDF processing failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_ingestion():
    """Test PDF ingestion into vector store."""
    print("\n" + "="*60)
    print("TEST 3: PDF Ingestion")
    print("="*60)
    
    # Find PDF files
    pdf_folder = Path(settings.PDF_FOLDER)
    pdf_files = list(pdf_folder.glob("*.pdf"))
    
    if not pdf_files:
        print("❌ No PDF files to ingest")
        return False
    
    # Test ingesting the first PDF
    test_pdf = pdf_files[0]
    print(f"🔄 Ingesting: {test_pdf.name}")
    
    try:
        stats = rag_pipeline.ingest_pdf(str(test_pdf))
        
        print(f"✅ Ingestion successful!")
        print(f"   • File: {stats['file_path']}")
        print(f"   • Pages: {stats['total_pages']}")
        print(f"   • Content blocks: {stats['content_blocks']}")
        print(f"   • Final chunks: {stats['final_chunks']}")
        print(f"   • Language distribution: {stats['language_distribution']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ingestion failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_querying():
    """Test querying the RAG pipeline."""
    print("\n" + "="*60)
    print("TEST 4: RAG Querying")
    print("="*60)
    
    # Test queries
    test_queries = [
        "What is the main topic of the document?",
        "What are the key findings?",
        "What data is presented?",
        "What are the conclusions?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n🔄 Query {i}: {query}")
        
        try:
            response = rag_pipeline.query(query, n_results=3)
            
            print(f"✅ Response received in {response.processing_time:.2f}s")
            print(f"📊 Confidence: {response.confidence:.3f}")
            print(f"📄 Answer: {response.answer[:200]}...")
            print(f"📚 Context documents: {len(response.context_documents)}")
            
            if response.language_info:
                print(f"🌐 Languages: {response.language_info}")
            
        except Exception as e:
            print(f"❌ Query failed: {e}")


def test_pipeline_stats():
    """Test getting pipeline statistics."""
    print("\n" + "="*60)
    print("TEST 5: Pipeline Statistics")
    print("="*60)
    
    try:
        stats = rag_pipeline.get_pipeline_stats()
        
        print("✅ Pipeline statistics:")
        print(f"   • Vector store documents: {stats['vector_store']['total_documents']}")
        print(f"   • Collection name: {stats['vector_store']['collection_name']}")
        print(f"   • Embedding model: {stats['vector_store']['embedding_model']}")
        print(f"   • LLM provider: {stats['llm_provider']}")
        print(f"   • LLM model: {stats['llm_model']}")
        print(f"   • Relevance threshold: {stats['relevance_threshold']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to get stats: {e}")
        return False


def main():
    """Run all tests."""
    print("🚀 Multi-lingual RAG Pipeline Test Suite")
    print("=" * 60)
    
    tests = [
        ("Pipeline Setup", test_pipeline_setup),
        ("PDF Processing", test_pdf_processing),
        ("PDF Ingestion", test_ingestion),
        ("RAG Querying", test_querying),
        ("Pipeline Statistics", test_pipeline_stats)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} PASSED")
            else:
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            print(f"❌ {test_name} ERROR: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The RAG pipeline is working correctly.")
    else:
        print("⚠️ Some tests failed. Please check the configuration and try again.")


if __name__ == "__main__":
    main()
