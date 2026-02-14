import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "a56790509ba14093a3ab7656faae4185")

# Application Settings
APP_TITLE = "AI News Situation Analyzer"
APP_ICON = "🧠"
LAYOUT = "wide"

# Analysis Settings
DEFAULT_TOPIC = "technology"
MAX_NEWS_ARTICLES = 20
DISPLAY_ARTICLES_COUNT = 10

# CSS Path
CSS_PATH = os.path.join("assets", "style.css")
