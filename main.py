import time
import schedule
import logging
from config import Config
from src.fetcher import NewsFetcher
from src.processor import NewsProcessor
from src.poster import XPoster

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def job():
    logging.info("Starting scheduled job...")
    
    fetcher = NewsFetcher(Config.RSS_URLS)
    processor = NewsProcessor(Config.GEMINI_API_KEY)
    poster = XPoster(
        Config.CONSUMER_KEY, 
        Config.CONSUMER_SECRET, 
        Config.ACCESS_TOKEN, 
        Config.ACCESS_TOKEN_SECRET, 
        dry_run=Config.DRY_RUN
    )

    # categories = ["defense", "govt", "stocks"]
    categories = ["defense"] # User requested only defense news
    
    for category in categories:
        logging.info(f"Fetching news for category: {category}")
        news_items = fetcher.fetch_news(category)
        
        for item in news_items:
            logging.info(f"Processing item: {item['title']}")
            processed_item = processor.process_item(item)
            tweet_content = processed_item['text']
            image_url = processed_item.get('image_url')
            
            logging.info("Posting tweet...")
            success = poster.post_tweet(tweet_content, image_url)
            
            if success:
                logging.info("Tweet posted (or dry run successful).")
                time.sleep(5) # Reduced wait time as requested
            else:
                logging.error("Failed to post tweet.")
                time.sleep(2) # Short wait on failure

    logging.info("Job finished.")

def main():
    logging.info("News Feeder Agent Started")
    logging.info(f"Dry Run Mode: {Config.DRY_RUN}")
    logging.info(f"Fetch Interval: {Config.FETCH_INTERVAL_MINUTES} minutes")

    # Run once immediately
    job()

    # Schedule
    schedule.every(Config.FETCH_INTERVAL_MINUTES).minutes.do(job)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
