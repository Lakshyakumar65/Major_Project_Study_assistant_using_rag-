from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag_engine import rag
import os
import shutil

app = FastAPI(title="AI Study Assistant")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data directory
DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")
os.makedirs(DATA_DIR, exist_ok=True)

class ChatRequest(BaseModel):
    question: str

@app.on_event("startup")
async def startup_event():
    """Initialize the RAG system on startup"""
    print("\n" + "="*50)
    print("Starting AI Study Assistant")
    print("="*50)
    
    # Load LLM
    print("\nLoading LLM model...")
    rag.load_llm()
    
    # Pre-index NCERT content if it exists
    ncert_path = os.path.join(DATA_DIR, "ncert_biology.txt")
    
    if os.path.exists(ncert_path):
        current_count = rag.collection.count()
        print(f"\nCurrent database: {current_count} chunks")
        
        if current_count == 0:
            print("\nPre-indexing NCERT Biology content...")
            try:
                with open(ncert_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    rag.ingest_text(content, source="NCERT Biology Class 10")
                print("NCERT Biology pre-indexed successfully!")
            except Exception as e:
                print(f"ERROR: Error indexing NCERT content: {e}")
        else:
            print("Database already populated")
    else:
        print(f"\nWARNING: NCERT Biology file not found at: {ncert_path}")
        print("   You can still upload your own .txt files")
    
    print("\n" + "="*50)
    print("AI Study Assistant is ready!")
    print("="*50 + "\n")

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload and index a text file"""
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt files are supported")
    
    try:
        # Save file
        file_path = os.path.join(DATA_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Read and ingest
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        if not content.strip():
            raise HTTPException(status_code=400, detail="File is empty")
        
        rag.ingest_text(content, source=file.filename)
        
        return {
            "message": f"Successfully uploaded and indexed {file.filename}",
            "filename": file.filename,
            "chunks_in_database": rag.collection.count()
        }
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File encoding error. Please ensure it's a valid UTF-8 text file")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")

@app.post("/chat")
async def chat(request: ChatRequest):
    response = rag.generate_response(request.question)
    return response

@app.get("/")
def read_root():
    return {"message": "AI Study Assistant Backend is running"}

@app.get("/status")
def get_status():
    """Get system status and statistics"""
    chunk_count = rag.collection.count()
    llm_loaded = rag.llm is not None
    
    return {
        "status": "online",
        "chunks_in_database": chunk_count,
        "llm_loaded": llm_loaded,
        "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
        "database": "ChromaDB"
    }
