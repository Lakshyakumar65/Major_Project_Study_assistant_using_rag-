# 🚀 Quick Start Guide - AI Study Assistant

## ✅ What's Been Built

A complete **offline AI-Powered Study Assistant** using RAG (Retrieval-Augmented Generation):
- Upload .txt study materials
- Ask questions and get AI-powered answers
- See source attribution showing which documents were used
- Pre-loaded with NCERT Class 10 Biology content
- Works 100% offline

## 📋 System Status

### ✅ Completed
- Backend RAG pipeline with semantic chunking
- Frontend chat interface
- NCERT Biology dataset (14,000+ words)
- Setup scripts and documentation
- Comprehensive test suite
- All core dependencies installed

### ⚠️ Note: LLM Inference
The `llama-cpp-python` library requires C++ build tools (Visual Studio Build Tools) which are not currently installed. The system will work **without** the LLM by returning the most relevant text chunks directly. This is still very useful for studying!

**To enable full LLM features:**
1. Install Visual Studio Build Tools (or MinGW on Windows)
2. Run: `py -m pip install llama-cpp-python`
3. Download model: `py download_model.py`

## 🎯 How to Start the System

### Method 1: Automated Start (Easiest)

```bash
start.bat
```

This will:
- Start the backend server on port 8000
- Start the frontend server on port 8080
- Automatically open your browser

### Method 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
py -m uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
py -m http.server 8080
```

**Browser:**
Open `http://localhost:8080`

## 🧪 Testing the System

### Run the Test Suite

```bash
py test_rag.py
```

This tests:
- Text chunking
- Embedding generation
- Document ingestion
- Semantic search
- Full RAG pipeline

### Manual Testing

1. **Start the system** (see above)
2. **Upload a test file:**
   - Create a simple .txt file with some content
   - Drag & drop or click to upload
   - Wait for "Upload Complete!" message

3. **Ask questions:**
   - Try: "What is photosynthesis?"
   - Try: "Explain respiration"
   - Try: "What is the human digestive system?"

4. **Check sources:**
   - Look at the source tags below each answer
   - These show which documents were used

## 📁 Project Structure

```
study_assistant/
├── backend/
│   ├── main.py              ← FastAPI server
│   ├── rag_engine.py        ← RAG pipeline
│   ├── database.py          ← ChromaDB setup
│   └── requirements.txt     ← Dependencies
├── frontend/
│   ├── index.html          ← Main page
│   ├── style.css           ← Styling
│   └── app.js              ← JavaScript logic
├── data/
│   └── ncert_biology.txt   ← Pre-loaded content
├── models/                  ← LLM models go here (optional)
├── test_rag.py             ← Test suite
├── setup.py                ← Automated setup
├── start.bat               ← Quick launcher
└── README.md               ← Full documentation
```

## 💡 Example Questions to Try

**Biology (Pre-loaded):**
- "What is photosynthesis?"
- "Explain the process of respiration"
- "What are the functions of the human digestive system?"
- "Describe natural selection"
- "What is DNA and how is it inherited?"
- "What are the parts of the human brain?"
- "Explain mitosis and meiosis"
- "What is the role of the nervous system?"

**After Uploading Your Own Notes:**
- Any question related to your uploaded content!

## ⚙️ Configuration

### Change Chunk Size
Edit `backend/rag_engine.py` line ~41:
```python
chunk_size: int = 300  # Adjust as needed
overlap: int = 50      # Adjust overlap
```

### Change Number of Results
Edit `backend/rag_engine.py` line ~119:
```python
n_results=4  # Number of chunks to retrieve
```

## 🔧 Troubleshooting

### Backend won't start
**Error:** `ModuleNotFoundError`
**Solution:** Dependencies might not be installed
```bash
py -m pip install -r backend/requirements.txt
```

### Frontend can't connect
**Error:** "Cannot connect to backend server"
**Solution:** Make sure backend is running
- Check: `http://localhost:8000/` should show JSON
- Restart backend if needed

### Database errors
**Solution:** Delete `backend/db/` folder and restart
- This will re-index everything from scratch

### Upload not working
**Solution:** Ensure file is plain text (.txt) and UTF-8 encoded

## 🎨 Features

✅ **Smart Upload** - Drag & drop .txt files  
✅ **Semantic Search** - Finds relevant content automatically  
✅ **Source Attribution** - Shows where answers came from  
✅ **Pre-loaded Content** - NCERT Biology ready to use  
✅ **Offline** - No internet needed after setup  
✅ **Beautiful UI** - Modern dark theme chat interface  
✅ **Error Handling** - Clear error messages  

## 📊 How It Works

```
1. User uploads .txt file
   ↓
2. Text is cleaned and chunked (300 chars each)
   ↓
3. Chunks are embedded using sentence-transformers
   ↓
4. Embeddings stored in ChromaDB
   ↓
5. User asks a question
   ↓
6. Question is embedded
   ↓
7. Top 4 most relevant chunks are retrieved
   ↓
8. Chunks are shown as the answer (or sent to LLM if available)
   ↓
9. Answer + sources displayed to user
```

## 🚀 Next Steps

1. **Start the system:**
   ```bash
   start.bat
   ```

2. **Try the pre-loaded biology content:**
   - Ask questions about photosynthesis, digestion, etc.

3. **Upload your own study materials:**
   - Create or find .txt files with your notes
   - Upload and start asking questions!

4. **(Optional) Enable LLM:**
   - Install C++ build tools
   - Install llama-cpp-python
   - Download a GGUF model

## 📚 Additional Resources

- **Full Documentation:** See `README.md`
- **Implementation Details:** See `walkthrough.md` in artifacts
- **Code Examples:** Check `test_rag.py` for usage examples

## ✨ Tips for Best Results

1. **Upload focused content** - Smaller, topic-specific files work better
2. **Ask specific questions** - "What is X?" works better than "Tell me everything"
3. **Check the sources** - See which documents were used for answers
4. **Use clear text** - Avoid special formatting in uploaded files
5. **Be patient** - First query after startup may be slower (model loading)

---

**🎉 You're all set! The system is ready to use.**

Start with `start.bat` and enjoy your AI-powered study assistant!
