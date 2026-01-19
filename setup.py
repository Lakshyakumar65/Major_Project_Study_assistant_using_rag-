"""
AI Study Assistant - Setup Script
This script sets up the complete RAG-based study assistant system
"""

import os
import sys
import subprocess
import urllib.request
import time

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_step(step, total, text):
    """Print step information"""
    print(f"[{step}/{total}] {text}")

def install_dependencies():
    """Install Python dependencies"""
    print_step(1, 5, "Installing Python dependencies...")
    
    requirements_path = os.path.join("backend", "requirements.txt")
    
    if not os.path.exists(requirements_path):
        print("❌ Error: requirements.txt not found!")
        return False
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_path, "--upgrade"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print_step(2, 5, "Creating necessary directories...")
    
    directories = [
        "data",
        "models",
        "backend/db"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"   ✓ Created: {directory}")
    
    print("✅ Directories created!")
    return True

def download_model():
    """Download LLM model"""
    print_step(3, 5, "Downloading LLM model (this may take a while)...")
    
    # Mistral 7B Instruct v0.2 Q4_K_M (smaller, faster)
    MODEL_URL = "https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF/resolve/main/mistral-7b-instruct-v0.2.Q4_K_M.gguf"
    MODEL_PATH = os.path.join("models", "model.gguf")
    
    if os.path.exists(MODEL_PATH):
        print(f"   ℹ️  Model already exists at {MODEL_PATH}")
        user_input = input("   Do you want to re-download? (y/n): ").lower()
        if user_input != 'y':
            print("   Skipping download...")
            return True
    
    print(f"   Downloading from: {MODEL_URL}")
    print(f"   This is a ~4GB file, please be patient...")
    
    try:
        def reporthook(count, block_size, total_size):
            global start_time
            if count == 0:
                start_time = time.time()
                return
            duration = time.time() - start_time
            progress_size = int(count * block_size)
            speed = int(progress_size / (1024 * duration)) if duration > 0 else 0
            percent = min(int(count * block_size * 100 / total_size), 100)
            
            # Create progress bar
            bar_length = 30
            filled_length = int(bar_length * percent / 100)
            bar = '█' * filled_length + '-' * (bar_length - filled_length)
            
            sys.stdout.write(f"\r   [{bar}] {percent}% | {progress_size / (1024*1024):.1f}/{total_size / (1024*1024):.1f} MB | {speed} KB/s")
            sys.stdout.flush()
        
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH, reporthook)
        print("\n✅ Model downloaded successfully!")
        return True
    except Exception as e:
        print(f"\n❌ Error downloading model: {e}")
        print("   You can manually download the model and place it in the 'models' folder")
        print(f"   URL: {MODEL_URL}")
        return False

def verify_installation():
    """Verify that all components are properly installed"""
    print_step(4, 5, "Verifying installation...")
    
    # Check Python packages
    try:
        import fastapi
        import uvicorn
        import chromadb
        import sentence_transformers
        import llama_cpp
        print("   ✓ All Python packages installed")
    except ImportError as e:
        print(f"   ❌ Missing package: {e}")
        return False
    
    # Check directories
    required_dirs = ["data", "models", "backend/db"]
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"   ✓ Directory exists: {directory}")
        else:
            print(f"   ❌ Missing directory: {directory}")
            return False
    
    # Check NCERT biology file
    ncert_path = os.path.join("data", "ncert_biology.txt")
    if os.path.exists(ncert_path):
        print(f"   ✓ NCERT Biology content found")
    else:
        print(f"   ⚠️  NCERT Biology content not found (will be created on first run)")
    
    # Check model
    model_path = os.path.join("models", "model.gguf")
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"   ✓ LLM model found ({size_mb:.1f} MB)")
    else:
        print(f"   ⚠️  LLM model not found (system will work with limited functionality)")
    
    print("✅ Verification complete!")
    return True

def provide_instructions():
    """Provide usage instructions"""
    print_step(5, 5, "Setup complete! Here's how to use the system:")
    
    print("\n📝 To start the backend server:")
    print("   cd backend")
    print("   uvicorn main:app --reload")
    
    print("\n📝 To start the frontend:")
    print("   cd frontend")
    print("   python -m http.server 8080")
    print("   Then open: http://localhost:8080")
    
    print("\n📝 Or use the start.bat script (Windows only):")
    print("   start.bat")
    
    print("\n💡 Features:")
    print("   • Upload .txt files for personalized study materials")
    print("   • Pre-loaded with NCERT Class 10 Biology content")
    print("   • Ask questions and get AI-powered answers")
    print("   • See source attribution for transparency")
    print("   • Works completely offline!")
    
    return True

def main():
    """Main setup function"""
    print_header("AI Study Assistant - Setup")
    
    print("Welcome to the AI Study Assistant setup!")
    print("This will install dependencies and download the LLM model (~4GB)\n")
    
    # Change to project directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Run setup steps
    steps = [
        install_dependencies,
        create_directories,
        download_model,
        verify_installation,
        provide_instructions
    ]
    
    for step_func in steps:
        if not step_func():
            print("\n❌ Setup failed! Please check the errors above.")
            sys.exit(1)
    
    print_header("🎉 Setup Complete!")
    print("\nYou're all set! Start the application using the instructions above.")

if __name__ == "__main__":
    main()
