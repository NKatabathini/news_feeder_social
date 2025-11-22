import feedparser
import json

url = "https://news.google.com/rss/search?q=Indian+Defense+News&hl=en-IN&gl=IN&ceid=IN:en"
feed = feedparser.parse(url)

if feed.entries:
    entry = feed.entries[0]
    # Print keys to see what's available
    print("Keys:", entry.keys())
    
    # Check for media content
    if 'media_content' in entry:
        print("Media Content:", entry.media_content)
    
    # Check description for img tags
    print("Description:", entry.description)
    
    # Print full entry for deep inspection
    print(json.dumps(entry, default=str, indent=2))
else:
    print("No entries found.")
