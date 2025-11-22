from typing import Dict

class NewsProcessor:
    def __init__(self, api_key: str = None):
        self.api_key = api_key

    def extract_image_url(self, url: str) -> str:
        try:
            import requests
            from bs4 import BeautifulSoup
            
            # Set a user agent to avoid being blocked
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                # Try og:image
                og_image = soup.find("meta", property="og:image")
                if og_image and og_image.get("content"):
                    return og_image["content"]
                # Try twitter:image
                twitter_image = soup.find("meta", name="twitter:image")
                if twitter_image and twitter_image.get("content"):
                    return twitter_image["content"]
        except Exception as e:
            print(f"Error extracting image: {e}")
        return None

    def process_item(self, item: Dict) -> Dict:
        title = item['title']
        link = item['link']
        category = item['category']
        
        image_url = self.extract_image_url(link)
        tweet_text = ""

        if self.api_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                # Use gemini-flash-latest as it was confirmed available in debug
                model = genai.GenerativeModel('gemini-flash-latest')
                
                prompt = f"""
                Rewrite this news headline into an engaging tweet (max 200 chars). 
                
                Guidelines:
                1. Focus on Indian Defense achievements and strength.
                2. Tone: Pro-India, patriotic, professional, and positive.
                3. Safety: Absolutely NO adult content, hate speech, or controversial political bashing. Keep it clean and defense-focused.
                4. Include 1-2 relevant hashtags (e.g., #IndianDefense #AtmanirbharBharat).
                5. Do NOT include the link in your output (I will add it).
                
                Headline: {title}
                Category: {category}
                """
                
                response = model.generate_content(prompt)
                if response.text:
                    # Clean up response
                    tweet_text = response.text.strip()
                    # Ensure it's not too long (leave room for link)
                    if len(tweet_text) > 230:
                         tweet_text = tweet_text[:227] + "..."
            except Exception as e:
                print(f"LLM Error: {e}. Falling back to default.")
                import time
                time.sleep(5) # Wait a bit on error to avoid hammering

        # Fallback if no API key or error or empty response
        if not tweet_text:
            hashtags = {
                "defense": "#IndianDefense #DefenseNews #India",
                "govt": "#IndianGovt #India",
                "stocks": "#StockMarket #IndiaStocks #Nifty"
            }
            tag_str = hashtags.get(category, "#News")
            tweet_text = f"{title}\n\n{tag_str}"
            if len(tweet_text) > 230:
                tweet_text = tweet_text[:227] + "..."
        
        return {
            "text": f"{tweet_text}\n{link}",
            "image_url": image_url
        }
