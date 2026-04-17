# How to View Chunks and Database Storage

## 📍 Where Data is Stored

### 1. **ChromaDB Database Files**
**Location**: Check your `CHROMA_DIR` setting (default: `./chroma_store` or `backend/chroma_store`)

**Path Examples**:
- Windows: `C:\Users\YourName\Documents\rag_chatbot_project\chroma_store\`
- Linux/Mac: `./chroma_store/` or `backend/chroma_store/`

**What's Inside**:
- `chroma.sqlite3` - SQLite database file (metadata)
- `[UUID folders]/` - Binary data files for embeddings and documents
  - `data_level0.bin` - Embedding vectors
  - `header.bin` - Index headers
  - `length.bin` - Length metadata

**To Check Your Path**:
```bash
# Visit this endpoint
GET http://localhost:8000/debug/vector-store

# Response shows:
{
  "chroma_dir": "/full/path/to/chroma_store",
  "collection": "rag_documents"
}
```

### 2. **PDF Files Storage**
**Location**: Check your `PDF_FOLDER` setting (default: `./pdfs`)

**Path Examples**:
- `C:\Users\YourName\Documents\rag_chatbot_project\pdfs\`
- Original uploaded PDFs are stored here

**To Check Your Path**:
```bash
GET http://localhost:8000/debug/vector-store

# Response shows:
{
  "pdf_folder": "/full/path/to/pdfs"
}
```

---

## 🔍 How to View Chunks

### Method 1: API Endpoints (Recommended)

#### **View All Chunks**
```bash
# Get first 10 chunks
GET http://localhost:8000/debug/chunks?limit=10&offset=0

# Get next 10 chunks
GET http://localhost:8000/debug/chunks?limit=10&offset=10

# Get 50 chunks at once
GET http://localhost:8000/debug/chunks?limit=50
```

**Response**:
```json
{
  "chunks": [
    {
      "id": "uuid-here",
      "index": 0,
      "text": "Full chunk text...",
      "text_preview": "First 200 chars...",
      "metadata": {
        "source": "document.pdf",
        "path": "/path/to/document.pdf",
        "chunk_index": 0,
        "total_chunks": 42
      },
      "source": "document.pdf",
      "chunk_index": 0,
      "total_chunks": 42
    },
    ...
  ],
  "returned": 10,
  "limit": 10,
  "offset": 0,
  "total_count": 150,
  "collection": "rag_documents"
}
```

#### **Filter Chunks by Source File**
```bash
# Get all chunks from a specific PDF
GET http://localhost:8000/debug/chunks?source=Annual_Report_2024-25_R.pdf&limit=100
```

#### **View Chunk Count by Source**
```bash
# See how many chunks each PDF has
GET http://localhost:8000/debug/chunks/by-source
```

**Response**:
```json
{
  "sources": {
    "Annual_Report_2024-25_R.pdf": 42,
    "Know_Your_Ministry_MoSPI.pdf": 38,
    "PLFS Monthly Bulletin May 2025.pdf": 25
  },
  "total_chunks": 105,
  "unique_sources": 3,
  "collection": "rag_documents"
}
```

### Method 2: Using Browser

1. **Open API Docs**: http://localhost:8000/docs
2. Navigate to **`GET /debug/chunks`**
3. Click "Try it out"
4. Set parameters:
   - `limit`: 10
   - `offset`: 0
   - `source`: (optional) filename
5. Click "Execute"

### Method 3: Using Python Script

Create a file `view_chunks.py`:

```python
import requests

# View chunks
response = requests.get("http://localhost:8000/debug/chunks", params={
    "limit": 20,
    "offset": 0
})

data = response.json()
print(f"Total chunks: {data['total_count']}")
print(f"Returned: {data['returned']}\n")

for chunk in data['chunks']:
    print(f"Chunk {chunk['index']}: {chunk['source']}")
    print(f"Preview: {chunk['text_preview']}\n")
    print("-" * 80)

# View by source
response = requests.get("http://localhost:8000/debug/chunks/by-source")
data = response.json()
print("\nChunks by source:")
for source, count in data['sources'].items():
    print(f"  {source}: {count} chunks")
```

### Method 4: Direct Database Access

You can also access ChromaDB directly using Python:

```python
from backend.core.vector_store import get_collection
from backend.core.config import settings

# Get collection
collection = get_collection()

# Get all chunks
results = collection.get(
    limit=100,
    include=["documents", "metadatas", "ids"]
)

# Print chunks
for i, (doc_id, text, metadata) in enumerate(zip(
    results['ids'],
    results['documents'],
    results['metadatas']
)):
    print(f"Chunk {i+1}:")
    print(f"  ID: {doc_id}")
    print(f"  Source: {metadata.get('source')}")
    print(f"  Text: {text[:200]}...")
    print()
```

---

## 📊 Database Statistics

### View Vector Store Stats
```bash
GET http://localhost:8000/debug/vector-store
```

**Response**:
```json
{
  "pdf_folder": "/path/to/pdfs",
  "chroma_dir": "/path/to/chroma_store",
  "collection": "rag_documents",
  "stats": {
    "collections": ["rag_documents"],
    "active": "rag_documents",
    "doc_count": 150,
    "doc_count_sample": 150
  }
}
```

### View Pipeline Stats
```bash
GET http://localhost:8000/api/v1/stats
```

---

## 🗂️ Chunk Structure

Each chunk in the database contains:

1. **ID**: Unique UUID identifier
2. **Text**: The actual chunk text (split from PDF)
3. **Embedding**: Vector representation (384 dimensions for all-MiniLM-L6-v2)
4. **Metadata**:
   - `source`: PDF filename
   - `path`: Full file path
   - `chunk_index`: Position in document (0, 1, 2...)
   - `total_chunks`: Total chunks from this PDF

### Chunking Details

- **Chunk Size**: 800 characters (default)
- **Chunk Overlap**: 120 characters (default)
- **Method**: Simple sliding window chunking
- **Location**: `backend/core/vector_store.py` → `_chunk()` function

---

## 🔧 Quick Commands

### Check if chunks exist:
```bash
curl http://localhost:8000/debug/vector-store
```

### View first 10 chunks:
```bash
curl http://localhost:8000/debug/chunks?limit=10
```

### Count chunks per PDF:
```bash
curl http://localhost:8000/debug/chunks/by-source
```

### View chunks from specific PDF:
```bash
curl "http://localhost:8000/debug/chunks?source=YourFile.pdf&limit=50"
```

---

## 📝 Example Workflow

1. **Upload a PDF**: Upload via frontend or API
2. **Check chunks indexed**: Response shows `chunks_indexed: 42`
3. **View the chunks**:
   ```bash
   GET /debug/chunks?source=YourFile.pdf
   ```
4. **Verify content**: Check chunk texts match PDF content
5. **Query the chunks**: Use `/chat` endpoint - it searches these chunks!

---

## 🎯 Summary

- **Database Location**: `CHROMA_DIR` (check with `/debug/vector-store`)
- **View Chunks**: `/debug/chunks` endpoint
- **Group by Source**: `/debug/chunks/by-source` endpoint
- **Total Count**: Check `total_count` in response
- **Filter**: Use `?source=filename.pdf` parameter

All chunks are searchable via the `/chat` endpoint which uses vector similarity search!

