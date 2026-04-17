#!/usr/bin/env python3
"""
Test script to verify all imports work correctly.
"""
import sys
import os
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

def test_imports():
    """Test all module imports."""
    print("🧪 Testing imports...")
    
    try:
        # Test core modules
        print("  📦 Testing core modules...")
        from core.config import settings
        print("    ✅ config.py")
        
        from core.llm_client import LLMClient
        print("    ✅ llm_client.py")
        
        from core.vector_store import get_collection
        print("    ✅ vector_store.py")
        
        from core.ocr_processor import process_pdf
        print("    ✅ ocr_processor.py")
        
        from core.text_splitter import split_text_into_chunks
        print("    ✅ text_splitter.py")
        
        from core.rag_pipeline import rag_pipeline
        print("    ✅ rag_pipeline.py")
        
        # Test API modules
        print("  📦 Testing API modules...")
        from api.schemas import QueryRequest
        print("    ✅ api/schemas.py")
        
        from api.endpoints import router
        print("    ✅ api/endpoints.py")
        
        # Test main app
        print("  📦 Testing main app...")
        from main import app
        print("    ✅ main.py")
        
        print("\n🎉 All imports successful!")
        return True
        
    except ImportError as e:
        print(f"\n❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

def main():
    """Main test function."""
    print("🚀 RAG Pipeline Import Test")
    print("=" * 40)
    
    if test_imports():
        print("\n✅ All modules can be imported successfully!")
        print("🚀 You can now start the server with: python start_server.py")
        return 0
    else:
        print("\n❌ Some imports failed. Please check the error messages above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
