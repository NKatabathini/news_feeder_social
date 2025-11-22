import feedparser
import json
import os
from typing import List, Dict

class NewsFetcher:
    def __init__(self, rss_urls: Dict[str, str], persistence_file="posted_links.json"):
        self.rss_urls = rss_urls
        self.persistence_file = persistence_file
        self.seen_links = self._load_seen_links()

    def _load_seen_links(self):
        if os.path.exists(self.persistence_file):
            try:
                with open(self.persistence_file, 'r') as f:
                    return set(json.load(f))
            except Exception as e:
                print(f"Error loading seen links: {e}")
                return set()
        return set()

    def _save_seen_links(self):
        try:
            with open(self.persistence_file, 'w') as f:
                json.dump(list(self.seen_links), f)
        except Exception as e:
            print(f"Error saving seen links: {e}")

    def fetch_news(self, category: str) -> List[Dict]:
        if category not in self.rss_urls:
            print(f"Error: Category {category} not found.")
            return []

        url = self.rss_urls[category]
        feed = feedparser.parse(url)
        
        news_items = []
        for entry in feed.entries[:5]: # Fetch top 5
            if entry.link not in self.seen_links:
                self.seen_links.add(entry.link)
                news_items.append({
                    "title": entry.title,
                    "link": entry.link,
                    "published": entry.published,
                    "category": category
                })
        
        # Save updated list
        self._save_seen_links()
        
        return news_items
