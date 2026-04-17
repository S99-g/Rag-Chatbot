# Project Structure

## Clean Multi-lingual RAG Pipeline

```
rag_chatbot_project/
├── backend/                          # Backend API and core logic
│   ├── __init__.py
│   ├── main.py                       # FastAPI application
│   ├── api/                          # API layer
│   │   ├── __init__.py
│   │   ├── endpoints.py              # FastAPI endpoints
│   │   └── schemas.py                # Pydantic schemas
│   ├── core/                         # Core modules
│   │   ├── __init__.py
│   │   ├── config.py                 # Configuration management
│   │   ├── llm_client.py             # LLM API client
│   │   ├── ocr_processor.py          # Multi-lingual OCR processing
│   │   ├── rag_pipeline.py           # Main RAG pipeline
│   │   ├── text_splitter.py          # Text splitting utilities
│   │   └── vector_store.py           # ChromaDB integration
│   └── chroma_store/                 # ChromaDB data storage
│       ├── chroma.sqlite3
│       └── d33f87e3-d152-4540-bdd0-3cc6bb3e101f/
│           ├── data_level0.bin
│           ├── header.bin
│           ├── length.bin
│           └── link_lists.bin
├── frontend/                         # React frontend
│   └── rag-ui/
│       ├── package.json
│       ├── vite.config.js
│       ├── src/
│       │   ├── App.jsx
│       │   ├── main.jsx
│       │   └── ...
│       └── ...
├── pdfs/                             # PDF documents for processing
│   ├── Annual_Report_2024-25_R.pdf
│   ├── ASI 2022-23 Volume I-compressed.pdf
│   ├── Key_employment_unemployment_indicators_PLFS_2024_final.pdf
│   ├── Know_Your_Ministry_MoSPI.pdf
│   └── PLFS Monthly Bulletin May 2025.pdf
├── requirements.txt                  # Python dependencies
├── config_example.env               # Configuration template
├── quick_start.py                   # Quick setup script
├── test_rag_pipeline.py             # Test suite
├── README.md                        # Project overview
├── SETUP_GUIDE.md                   # Detailed setup instructions
└── PROJECT_STRUCTURE.md             # This file
```

## Core Modules

### Backend Core (`backend/core/`)

- **`config.py`** - Centralized configuration management
- **`llm_client.py`** - External LLM API client (OpenAI, Anthropic, Google)
- **`ocr_processor.py`** - Multi-lingual OCR for Hindi, Tamil, Gujarati, English
- **`rag_pipeline.py`** - Main RAG pipeline orchestration
- **`text_splitter.py`** - LangChain text splitting utilities
- **`vector_store.py`** - ChromaDB vector store integration

### API Layer (`backend/api/`)

- **`endpoints.py`** - FastAPI REST endpoints
- **`schemas.py`** - Pydantic data models

### Main Application

- **`main.py`** - FastAPI application with CORS and routing

## Key Features

- ✅ **Multi-lingual OCR**: Hindi, Tamil, Gujarati, English support
- ✅ **External LLM APIs**: OpenAI, Anthropic, Google Gemini
- ✅ **Vector Store**: ChromaDB with sentence transformers
- ✅ **Text Processing**: LangChain text splitters
- ✅ **REST API**: FastAPI with comprehensive endpoints
- ✅ **Language Detection**: Automatic detection with confidence scores
- ✅ **No Translation**: Preserves original language text

## Removed Files

The following files were removed during cleanup:

- `API_CONFIGURATION_GUIDE.md` - Redundant with SETUP_GUIDE.md
- `test_llm_latency.py` - Replaced by test_rag_pipeline.py
- `backend/core/data_schemas.py` - Integrated into API schemas
- `backend/core/llm_setup.py` - Replaced by llm_client.py
- `backend/core/pdf_processor.py` - Replaced by ocr_processor.py
- `backend/core/rag_chain.py` - Integrated into rag_pipeline.py
- `backend/core/rag_integration.py` - Integrated into rag_pipeline.py
- `backend/core/rag_setup.py` - Replaced by rag_pipeline.py
- `backend/core/retriever.py` - Integrated into vector_store.py
- `backend/core/session_manager.py` - Not needed for current implementation
- `backend/core/performance_monitor.py` - Integrated into core modules
- `backend/dev.ps1` - Development script not needed
- `backend/requirements.txt` - Duplicate of root requirements.txt

## Getting Started

1. **Quick Start:**
   ```bash
   python quick_start.py
   ```

2. **Configure:**
   ```bash
   copy config_example.env .env
   # Edit .env with your API keys
   ```

3. **Test:**
   ```bash
   python test_rag_pipeline.py
   ```

4. **Run:**
   ```bash
   cd backend
   python -m uvicorn main:app --reload
   ```

The project is now clean and optimized with a clear, modular structure! 🚀
