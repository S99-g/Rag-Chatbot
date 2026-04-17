#!/usr/bin/env python3
"""
Quick start script for the multi-lingual RAG pipeline.
"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append('backend')

def check_requirements():
    """Check if all requirements are met."""
    print("🔍 Checking requirements...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        print("📝 Please copy config_example.env to .env and configure it")
        return False
    
    # Check if pdfs folder exists
    if not os.path.exists('pdfs'):
        print("📁 Creating pdfs folder...")
        os.makedirs('pdfs', exist_ok=True)
    
    # Check if requirements.txt exists
    if not os.path.exists('requirements.txt'):
        print("❌ requirements.txt not found")
        return False
    
    print("✅ Requirements check passed")
    return True

def install_dependencies():
    """Install Python dependencies."""
    print("\n📦 Installing dependencies...")
    
    try:
        import subprocess
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Failed to install dependencies: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def test_imports():
    """Test if all modules can be imported."""
    print("\n🧪 Testing imports...")
    
    try:
        from backend.core.config import settings
        from backend.core.rag_pipeline import rag_pipeline
        print("✅ Core modules imported successfully")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def main():
    """Main quick start function."""
    print("🚀 Multi-lingual RAG Pipeline Quick Start")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        print("\n❌ Requirements check failed. Please fix the issues above.")
        return
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Failed to install dependencies. Please check the error messages.")
        return
    
    # Test imports
    if not test_imports():
        print("\n❌ Import test failed. Please check the error messages.")
        return
    
    print("\n🎉 Quick start completed successfully!")
    print("\nNext steps:")
    print("1. Configure your API key in .env file")
    print("2. Add PDF files to the pdfs/ folder")
    print("3. Run: python test_rag_pipeline.py")
    print("4. Start the API server: cd backend && python -m uvicorn main:app --reload")
    print("\n📖 For detailed setup instructions, see SETUP_GUIDE.md")

if __name__ == "__main__":
    main()
