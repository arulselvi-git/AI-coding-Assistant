import os
from dotenv import load_dotenv

load_dotenv()

# Gemini AI API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-1.5-flash"

# Database Configuration (MySQL with fallback)
MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "database": os.getenv("MYSQL_DATABASE", "codepilot_db"),
    "port": int(os.getenv("MYSQL_PORT", 3306))
}

# Application Constants
APP_TITLE = "CodePilot AI"
APP_SUBTITLE = "Your Personal AI Coding Assistant"

SUPPORTED_LANGUAGES = [
    "Python",
    "Java",
    "JavaScript",
    "TypeScript",
    "C",
    "C++",
    "Go",
    "Rust",
    "PHP",
    "SQL"
]

DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]
