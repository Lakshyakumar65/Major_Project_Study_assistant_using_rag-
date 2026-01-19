# AI Study Assistant - RAG System

A complete **offline AI-Powered Study Assistant** using Retrieval-Augmented Generation (RAG). Upload your study materials, ask questions, and get accurate answers with source attribution!

## 🌟 Features

- ✅ **Text Document Upload**: Upload `.txt` files containing your study materials
- ✅ **Semantic Search**: Advanced vector-based search using ChromaDB
- ✅ **AI-Powered Answers**: Powered by Mistral 7B Instruct (GGUF format)
- ✅ **Source Attribution**: See exactly which documents were used to answer your question
- ✅ **Pre-loaded Content**: Comes with NCERT Class 10 Biology textbook content
- ✅ **100% Offline**: Works completely offline after initial setup
- ✅ **Beautiful UI**: Modern, dark-themed chat interface
- ✅ **Smart Chunking**: Semantic text chunking with 300-character chunks and 50-character overlap

## 🏗️ Architecture

### Backend (Python/FastAPI)
- **Document Processing**: Text extraction, cleaning, and chunking
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Vector Database**: ChromaDB (persistent storage)
- **LLM**: Mistral-7B-Instruct-v0.2 via llama-cpp-python
- **API**: FastAPI with CORS support

### Frontend (HTML/CSS/JavaScript)
- **Chat Interface**: Real-time messaging with source display
- **File Upload**: Drag & drop or click to upload
- **Status Indicators**: Live backend connection status
- **Responsive Design**: Works on different screen sizes

## 📋 Requirements

- Python 3.8 or higher
- ~6 GB free disk space (for model and dependencies)
- 8 GB RAM recommended
- Windows OS (or modify `start.bat` for Linux/Mac)

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

1. **Run the setup script:**
   ```bash
   python setup.py
   ```
   This will:
   - Install all Python dependencies
   - Create necessary directories
   - Download the Mistral 7B model (~4GB)
   - Verify the installation

2. **Start the application:**
   ```bash
   start.bat
   ```
   This will automatically:
   - Start the backend server (port 8000)
   - Start the frontend server (port 8080)
   - Open your browser

### Option 2: Manual Setup

1. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Download the LLM model:**
   ```bash
   python download_model.py
   ```

3. **Start the backend:**
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

4. **Start the frontend (in a new terminal):**
   ```bash
   cd frontend
   python -m http.server 8080
   ```

5. **Open your browser:**
   Navigate to `http://localhost:8080`

## 📚 Usage

### Asking Questions

1. Type your question in the chat input
2. Press Enter or click the send button
3. Wait for the AI to process and respond
4. View the answer along with source documents

**Example Questions (Biology):**
- "What is photosynthesis?"
- "Explain the process of respiration"
- "What are the differences between mitosis and meiosis?"
- "Describe the human digestive system"
- "What is natural selection?"

### Uploading Study Materials

1. Click the upload area in the sidebar
2. Select a `.txt` file (or drag & drop)
3. Wait for processing (chunking and embedding)
4. Ask questions about your uploaded content!

**Tip**: Only `.txt` files are supported. Convert PDFs or Word documents to plain text before uploading.

## 🔧 Configuration

### Changing the LLM Model

Edit `backend/rag_engine.py`:
```python
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../models/model.gguf")
```

You can use any GGUF model from HuggingFace:
- Mistral 7B Instruct (default)
- Llama 2 7B Chat
- Gemma 2B/7B
- Phi-2

Download from: https://huggingface.co/models

### Adjusting Chunk Size

Edit `backend/rag_engine.py`:
```python
def chunk_text(self, text: str, chunk_size: int = 300, overlap: int = 50):
```

- `chunk_size`: Number of characters per chunk (default: 300)
- `overlap`: Number of overlapping characters (default: 50)

### Changing Retrieval Settings

Edit `backend/rag_engine.py` in the `generate_response` method:
```python
retrieval_result = self.query(question, n_results=4)  # Number of chunks to retrieve
```

## 📁 Project Structure

```
study_assistant/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── rag_engine.py        # RAG pipeline implementation
│   ├── database.py          # ChromaDB setup
│   ├── requirements.txt     # Python dependencies
│   └── db/                  # ChromaDB storage (created automatically)
├── frontend/
│   ├── index.html          # Main HTML file
│   ├── style.css           # Styling
│   └── app.js              # JavaScript logic
├── data/
│   └── ncert_biology.txt   # Pre-loaded biology content
├── models/
│   └── model.gguf          # LLM model (downloaded by setup)
├── setup.py                # Automated setup script
├── download_model.py       # Model download utility
├── start.bat               # Windows launcher
└── README.md               # This file
```

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/

# System status
curl http://localhost:8000/status

# Ask a question
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is photosynthesis?"}'
```

### Test File Upload

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@your_file.txt"
```

## 🐛 Troubleshooting

### Backend won't start
- **Error**: `ModuleNotFoundError`
  - **Solution**: Run `pip install -r backend/requirements.txt`

- **Error**: `Model not found`
  - **Solution**: Run `python download_model.py` or manually download model to `models/model.gguf`

### Frontend can't connect
- **Error**: "Cannot connect to backend server"
  - **Solution**: Make sure backend is running on port 8000
  - Check: `http://localhost:8000/` should show a JSON response

### Slow responses
- **Issue**: LLM takes a long time to respond
  - **Solution**: Use a smaller model (Q4_K_M quantization) or reduce context size
  - Check: Ensure you have enough RAM (8GB+ recommended)

### ChromaDB errors
- **Error**: Database corruption
  - **Solution**: Delete `backend/db/` folder and restart (will re-index)

### Upload not working
- **Issue**: File upload fails
  - **Solution**: Ensure file is UTF-8 encoded plain text
  - Convert: Use Notepad++ or similar to save as UTF-8

## 🔒 Privacy & Security

- **100% Offline**: All data stays on your machine
- **No External APIs**: No data sent to external servers
- **Local Storage**: Documents and embeddings stored locally in ChromaDB
- **No Tracking**: No analytics or telemetry

## ⚡ Performance Tips

1. **Use smaller models** for faster responses (Q4_K_M quantization)
2. **Reduce n_results** in query (fewer chunks = faster)
3. **Optimize chunk size** based on your content
4. **Clear old data** from database periodically
5. **Use SSD** for better database performance

## 🤝 Contributing

This is a personal project, but feel free to:
- Report issues
- Suggest improvements
- Fork and customize
- Share your experience

## 📝 License

MIT License - Feel free to use for personal or educational purposes.

## 🙏 Credits

- **Sentence Transformers**: For embedding models
- **ChromaDB**: For vector database
- **llama.cpp**: For GGUF model inference
- **FastAPI**: For backend framework
- **Mistral AI**: For the Mistral 7B model

## 📧 Support

If you encounter issues:
1. Check the troubleshooting section
2. Review the console logs (backend terminal)
3. Check browser console (F12) for frontend errors
4. Ensure all dependencies are installed

## 🎓 Educational Use

This project is designed for educational purposes and demonstrates:
- RAG (Retrieval-Augmented Generation) architecture
- Vector databases and semantic search
- LLM integration with local models
- Full-stack application development
- Offline AI systems

---

**Happy Studying! 📚🤖**
