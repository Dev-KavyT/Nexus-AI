
import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the root .env file
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)

# Groq Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

# Supabase Configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing!")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing!")

# Validate environment variables
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing!")

if not SUPABASE_URL:
    raise ValueError("SUPABASE_URL is missing!")

if not SUPABASE_KEY:
    raise ValueError("SUPABASE_KEY is missing!")
