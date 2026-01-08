import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    
    # Model Configuration
    LLM_MODEL = "gpt-4o"  # Or "gpt-3.5-turbo", "gemini-pro"
    EMBEDDING_MODEL = "text-embedding-3-small"
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    CHROMA_DB_DIR = os.path.join(DATA_DIR, "chroma_db")
    
    # Memory
    MEMORY_FILE = os.path.join(DATA_DIR, "memory.json")
    
    # Tesseract path (if needed for Windows)
    # TESSERACT_CMD = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
