# Multi-lingual RAG Pipeline

A robust Retrieval-Augmented Generation (RAG) pipeline with multi-lingual OCR support for Indian languages (Hindi, Tamil, Gujarati, and English) using external LLM APIs and ChromaDB vector store.

## 🌟 Features

- **Multi-lingual OCR**: Support for Hindi, Tamil, Gujarati, and English
- **External LLM APIs**: OpenAI, Anthropic, Google Gemini
- **Vector Store**: ChromaDB with sentence transformers
- **Text Processing**: LangChain text splitters
- **FastAPI Backend**: RESTful API endpoints
- **Language Detection**: Automatic language detection with confidence scores
- **No Translation**: Preserves original language text
- **Robust Error Handling**: Graceful fallbacks and comprehensive logging

## 🚀 Quick Start

1. **Clone and setup:**
   ```bash
   git clone <repository-url>
   cd rag_chatbot_project
   python quick_start.py
   ```

2. **Configure environment:**
   ```bash
   copy config_example.env .env
   # Edit .env with your API keys
   ```

3. **Install Tesseract OCR:**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install with language data for Hindi, Tamil, Gujarati
   - See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions

4. **Test the pipeline:**
   ```bash
   python test_rag_pipeline.py
   ```

5. **Start the API server:**
   ```bash
   cd backend
   python -m uvicorn main:app --reload
   ```

## 📁 Project Structure

```
rag_chatbot_project/
├── backend/
│   ├── core/                    # Core modules
│   │   ├── config.py           # Configuration
│   │   ├── ocr_processor.py    # Multi-lingual OCR
│   │   ├── llm_client.py       # LLM API client
│   │   ├── vector_store.py     # ChromaDB integration
│   │   ├── text_splitter.py    # Text splitting
│   │   └── rag_pipeline.py     # Main RAG pipeline
│   ├── api/                    # API endpoints
│   │   ├── schemas.py          # API schemas
│   │   └── endpoints.py        # FastAPI endpoints
│   └── main.py                 # FastAPI app
├── pdfs/                       # PDF documents
├── chroma_store/               # ChromaDB data
├── requirements.txt            # Dependencies
├── config_example.env          # Configuration template
├── test_rag_pipeline.py        # Test script
├── quick_start.py              # Quick start script
├── SETUP_GUIDE.md              # Detailed setup guide
└── README.md                   # This file
```

## 🔧 Configuration

### Environment Variables

```env
# LLM API Configuration
LLM_API_TYPE=openai
LLM_API_KEY=your_api_key_here
LLM_MODEL=gpt-3.5-turbo

# OCR Configuration
TESSERACT_PATH=C:\Program Files\Tesseract-OCR\tesseract.exe
OCR_LANGUAGES=eng+hin+tam+guj

# Vector Store Configuration
CHROMA_DIR=./chroma_store
COLLECTION_NAME=rag_documents

# RAG Configuration
PDF_FOLDER=./pdfs
RELEVANCE_THRESHOLD=0.35
```

### Supported LLM Providers

- **OpenAI**: GPT-3.5, GPT-4, etc.
- **Anthropic**: Claude models
- **Google**: Gemini models

## 📖 Usage

### Python API

```python
from backend.core.rag_pipeline import rag_pipeline

# Process and ingest a PDF
stats = rag_pipeline.ingest_pdf("document.pdf")
print(f"Ingested {stats['final_chunks']} chunks")

# Query the pipeline
response = rag_pipeline.query("What is the main topic?")
print(f"Answer: {response.answer}")
print(f"Confidence: {response.confidence}")
```

### REST API

```bash
# Query the pipeline
curl -X POST "http://localhost:8000/api/v1/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic?", "n_results": 5}'

# Ingest PDFs
curl -X POST "http://localhost:8000/api/v1/ingest" \
  -H "Content-Type: application/json" \
  -d '{"pdf_paths": ["./pdfs/document.pdf"]}'

# Get statistics
curl -X GET "http://localhost:8000/api/v1/stats"
```

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_rag_pipeline.py
```

Tests include:
- Pipeline configuration
- PDF processing with OCR
- Vector store ingestion
- RAG querying
- Pipeline statistics

## 📚 Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)**: Detailed setup instructions
- **[API Documentation](http://localhost:8000/docs)**: Interactive API docs (when server is running)

## 🔍 Troubleshooting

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

### Debug Mode

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🚀 Performance

The pipeline is optimized for:
- **Fast OCR processing** with multi-language support
- **Efficient vector storage** with ChromaDB
- **Scalable API** with FastAPI
- **Robust error handling** with graceful fallbacks

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Tesseract OCR** for multi-language text recognition
- **ChromaDB** for vector storage
- **LangChain** for text processing
- **FastAPI** for the web framework
- **Sentence Transformers** for embeddings

## 📞 Support

If you encounter issues:

1. Check the [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. Run the test suite: `python test_rag_pipeline.py`
3. Check the logs for detailed error messages
4. Verify all dependencies are installed correctly

---

**Ready to process your multi-lingual documents with state-of-the-art OCR capabilities!** 🚀
