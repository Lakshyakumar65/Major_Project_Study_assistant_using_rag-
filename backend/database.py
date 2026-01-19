import chromadb
from chromadb.config import Settings
import os

# Persist data in the 'db' folder within the backend directory
DB_DIR = os.path.join(os.path.dirname(__file__), "db")

def get_chroma_client():
    return chromadb.PersistentClient(path=DB_DIR)

def get_collection(name="study_materials"):
    client = get_chroma_client()
    # get_or_create_collection is the standard way to retrieve a collection
    return client.get_or_create_collection(name=name)
