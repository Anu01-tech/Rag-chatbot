import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    # Using Ollama (free local models)
    LLM_MODEL: str = "llama3.2"
    EMBEDDING_MODEL: str = "all-minilm"
    
    CHROMA_PERSIST_DIRECTORY: str = "./data/chroma_db"
    TEMPERATURE: float = 0.3
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    TOP_K: int = 4

settings = Settings()