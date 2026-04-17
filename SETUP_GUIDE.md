# Multi-lingual RAG Pipeline Setup Guide

## Overview

This guide will help you set up a robust RAG (Retrieval-Augmented Generation) pipeline with multi-lingual OCR support for Indian languages (Hindi, Tamil, Gujarati, and English) using external LLM APIs and ChromaDB vector store.

## Features

- ✅ **Multi-lingual OCR**: Support for Hindi, Tamil, Gujarati, and English
- ✅ **External LLM APIs**: OpenAI, Anthropic, Google Gemini
- ✅ **Vector Store**: ChromaDB with sentence transformers
- ✅ **Text Processing**: LangChain text splitters
- ✅ **FastAPI Backend**: RESTful API endpoints
- ✅ **Language Detection**: Automatic language detection with confidence scores
- ✅ **No Translation**: Preserves original language text

## Prerequisites

- Python 3.8+
- Windows 10/11 (for Tesseract OCR)
- Administrator privileges (for Tesseract installation)

## Step 1: Install Tesseract OCR

### Download and Install Tesseract

1. **Download Tesseract OCR:**
   - Go to: https://github.com/UB-Mannheim/tesseract/wiki
   - Download the latest Windows installer (e.g., `tesseract-ocr-w64-setup-5.3.3.20231005.exe`)

2. **Install Tesseract:**
   - Run the installer as Administrator
   - **Important:** Check "Additional language data (download)" during installation
   - Install to default location: `C:\Program Files\Tesseract-OCR\`

### Download Language Training Data

1. **Navigate to Tesseract data directory:**
   ```
   C:\Program Files\Tesseract-OCR\tessdata\
   ```

2. **Download language files:**
   - **Hindi:** https://github.com/tesseract-ocr/tessdata/raw/main/hin.traineddata
   - **Tamil:** https://github.com/tesseract-ocr/tessdata/raw/main/tam.traineddata
   - **Gujarati:** https://github.com/tesseract-ocr/tessdata/raw/main/guj.traineddata

3. **Place files in tessdata folder:**
   - Copy the downloaded `.traineddata` files to `C:\Program Files\Tesseract-OCR\tessdata\`

### Verify Installation

```cmd
# Test Tesseract
tesseract --version
tesseract --list-langs
```

Should show: `eng`, `hin`, `tam`, `guj`

## Step 2: Install Python Dependencies

```bash
# Install dependencies
pip install -r requirements.txt
```

## Step 3: Configure Environment

1. **Copy the example configuration:**
   ```bash
   copy config_example.env .env
   ```

2. **Edit `.env` file with your settings:**
   ```env
   # LLM API Configuration
   LLM_API_TYPE=openai
   LLM_API_KEY=your_api_key_here
   LLM_MODEL=gpt-3.5-turbo
   
   # OCR Configuration
   TESSERACT_PATH=C:\Program Files\Tesseract-OCR\tesseract.exe
   OCR_LANGUAGES=eng+hin+tam+guj
   
   # Other settings...
   ```

### API Key Setup

#### OpenAI
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Set `LLM_API_KEY` in your `.env` file

#### Anthropic
1. Go to https://console.anthropic.com/
2. Create a new API key
3. Set `LLM_API_KEY` in your `.env` file

#### Google Gemini
1. Go to https://aistudio.google.com/app/apikey
2. Create a new API key
3. Set `LLM_API_KEY` in your `.env` file

## Step 4: Prepare PDF Files

1. **Create PDFs folder:**
   ```bash
   mkdir pdfs
   ```

2. **Add your PDF files** containing text and images in Hindi, Tamil, Gujarati, or English

## Step 5: Test the Pipeline

```bash
# Run the test suite
python test_rag_pipeline.py
```

This will test:
- Pipeline configuration
- PDF processing with OCR
- Vector store ingestion
- RAG querying
- Pipeline statistics

## Step 6: Start the API Server

```bash
# Start the FastAPI server
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API Base:** http://localhost:8000
- **Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/api/v1/health

## API Usage

### Query the RAG Pipeline

```bash
curl -X POST "http://localhost:8000/api/v1/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is the main topic of the document?",
    "n_results": 5
  }'
```

### Ingest PDFs

```bash
curl -X POST "http://localhost:8000/api/v1/ingest" \
  -H "Content-Type: application/json" \
  -d '{
    "pdf_paths": ["./pdfs/document1.pdf", "./pdfs/document2.pdf"],
    "chunk_size": 1000,
    "chunk_overlap": 200
  }'
```

### Get Pipeline Statistics

```bash
curl -X GET "http://localhost:8000/api/v1/stats"
```

## Python Usage

### Basic Usage

```python
from backend.core.rag_pipeline import rag_pipeline

# Process and ingest a PDF
stats = rag_pipeline.ingest_pdf("path/to/document.pdf")
print(f"Ingested {stats['final_chunks']} chunks")

# Query the pipeline
response = rag_pipeline.query("What is the main topic?")
print(f"Answer: {response.answer}")
print(f"Confidence: {response.confidence}")
```

### Advanced Usage

```python
# Process PDF with custom settings
result = rag_pipeline.process_pdf_for_ingestion("document.pdf")
print(f"Found {len(result.content_blocks)} content blocks")

# Ingest multiple PDFs
pdf_paths = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
stats_list = rag_pipeline.ingest_multiple_pdfs(pdf_paths)

# Query with more context
response = rag_pipeline.query("What are the key findings?", n_results=10)
print(f"Retrieved {len(response.context_documents)} context documents")
```

## Troubleshooting

### Common Issues

1. **Tesseract not found:**
   - Verify installation path in `.env` file
   - Check if Tesseract is in system PATH

2. **Language files missing:**
   - Ensure `.traineddata` files are in `tessdata` folder
   - Verify file names are exact: `hin.traineddata`, `tam.traineddata`, `guj.traineddata`

3. **API key errors:**
   - Check `.env` file configuration
   - Verify API key is valid and has sufficient credits

4. **Import errors:**
   - Run `pip install -r requirements.txt`
   - Check Python version compatibility

5. **PDF processing fails:**
   - Ensure PDF files are not corrupted
   - Check file permissions
   - Verify PyMuPDF installation

### Debug Mode

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Performance Optimization

1. **Chunk Size:** Adjust `chunk_size` and `chunk_overlap` based on your document types
2. **Batch Processing:** Process multiple PDFs in batches for better performance
3. **Model Selection:** Choose appropriate LLM models based on your needs and budget
4. **Vector Store:** Monitor ChromaDB performance and adjust settings as needed

## File Structure

```
rag_chatbot_project/
├── backend/
│   ├── core/
│   │   ├── config.py              # Configuration
│   │   ├── ocr_processor.py       # Multi-lingual OCR
│   │   ├── llm_client.py          # LLM API client
│   │   ├── vector_store.py        # ChromaDB integration
│   │   ├── text_splitter.py       # Text splitting
│   │   └── rag_pipeline.py        # Main RAG pipeline
│   ├── api/
│   │   ├── schemas.py             # API schemas
│   │   └── endpoints.py           # FastAPI endpoints
│   └── main.py                    # FastAPI app
├── pdfs/                          # PDF documents
├── chroma_store/                  # ChromaDB data
├── requirements.txt               # Dependencies
├── config_example.env             # Configuration template
├── test_rag_pipeline.py           # Test script
└── SETUP_GUIDE.md                 # This guide
```

## Next Steps

1. **Test with your documents:** Add PDFs with Indian language content
2. **Fine-tune settings:** Adjust chunk sizes and thresholds
3. **Monitor performance:** Use the statistics endpoints
4. **Scale up:** Process larger document collections
5. **Integrate:** Connect with your applications

## Support

If you encounter issues:

1. Check the logs for detailed error messages
2. Verify all dependencies are installed correctly
3. Test Tesseract command-line functionality
4. Ensure API keys are valid and configured
5. Check file permissions and paths

The multi-lingual RAG pipeline is now ready to process your documents with state-of-the-art OCR capabilities! 🚀
