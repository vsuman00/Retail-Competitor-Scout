"""
Configuration settings for NeoStats Retail Competitor Scout.
Loads environment variables and defines application constants.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Model Configuration
DEFAULT_MODEL = "meta-llama/llama-3.3-70b-instruct"  # or "meta-llama/llama-3.1-70b-instruct"
TEMPERATURE = 0.7
MAX_TOKENS = 2048

# OpenRouter Configuration
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Document Processing
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MOCK_PDF_PATH = DATA_DIR / "NeoStats_Spring_Catalog.pdf"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

def validate_api_key():
    """Validate that the OpenRouter API key is set."""
    if not OPENROUTER_API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY not found in environment variables. "
            "Please create a .env file with your API key."
        )
    return True
