import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    CONSUMER_KEY = os.getenv("CONSUMER_KEY")
    CONSUMER_SECRET = os.getenv("CONSUMER_SECRET")
    ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
    ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")
    
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    DRY_RUN = os.getenv("DRY_RUN", "True").lower() == "true"
    FETCH_INTERVAL_MINUTES = int(os.getenv("FETCH_INTERVAL_MINUTES", "60"))

    # RSS Feeds
    RSS_URLS = {
        "defense": "https://news.google.com/rss/search?q=Indian+Defense+News&hl=en-IN&gl=IN&ceid=IN:en",
        "govt": "https://news.google.com/rss/search?q=Indian+Government+News&hl=en-IN&gl=IN&ceid=IN:en"
    }
