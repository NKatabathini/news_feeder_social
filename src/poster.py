import tweepy
import logging

class XPoster:
    def __init__(self, consumer_key, consumer_secret, access_token, access_token_secret, dry_run=False):
        self.dry_run = dry_run
        if not dry_run:
            auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
            auth.set_access_token(access_token, access_token_secret)
            self.api = tweepy.API(auth)
            self.client = tweepy.Client(
                consumer_key=consumer_key,
                consumer_secret=consumer_secret,
                access_token=access_token,
                access_token_secret=access_token_secret
            )

    def post_tweet(self, content: str, image_url: str = None):
        if self.dry_run:
            print(f"[DRY RUN] Posting tweet:\n{content}")
            if image_url:
                print(f"[DRY RUN] With Image: {image_url}")
            print("-" * 20)
            return True

        try:
            media_id = None
            if image_url:
                try:
                    import requests
                    import tempfile
                    import os
                    
                    # Download image
                    response = requests.get(image_url, stream=True)
                    if response.status_code == 200:
                        # Create temp file
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
                            for chunk in response.iter_content(1024):
                                temp.write(chunk)
                            temp_path = temp.name
                        
                        # Upload to Twitter (v1.1 API)
                        print(f"Uploading image from {image_url}...")
                        media = self.api.media_upload(filename=temp_path)
                        media_id = media.media_id
                        
                        # Cleanup
                        os.remove(temp_path)
                    else:
                        print(f"Failed to download image: {response.status_code}")
                except Exception as e:
                    print(f"Error uploading image: {e}")

            # Post Tweet (v2 API)
            if media_id:
                self.client.create_tweet(text=content, media_ids=[media_id])
            else:
                self.client.create_tweet(text=content)
                
            print("Tweet posted successfully.")
            return True
        except tweepy.errors.Forbidden as e:
            print(f"Error posting tweet: {e}")
            if "403" in str(e) and "permission" in str(e).lower():
                print("\n" + "!"*50)
                print("CRITICAL ERROR: X.com Write Permissions Missing")
                print("!"*50)
                print("1. Go to the Twitter Developer Portal (developer.twitter.com).")
                print("2. Select your Project and App.")
                print("3. Go to 'User authentication settings'.")
                print("4. Change 'App permissions' from 'Read' to 'Read and Write'.")
                print("5. Save changes.")
                print("6. IMPORTANT: Go to 'Keys and tokens' and REGENERATE your Access Token and Secret.")
                print("7. Update your .env file with the NEW tokens.")
                print("!"*50 + "\n")
            return False
        except tweepy.errors.Unauthorized as e:
            print(f"Error posting tweet: {e}")
            print("\n" + "!"*50)
            print("CRITICAL ERROR: 401 Unauthorized")
            print("!"*50)
            print("This means your keys are invalid.")
            print("1. Check if you copied the keys correctly into .env")
            print("2. Ensure you are using 'API Key' and 'API Key Secret' (NOT Client ID).")
            print("3. Ensure you are using 'Access Token' and 'Access Token Secret'.")
            print("4. Did you regenerate them after changing permissions? You MUST.")
            print("!"*50 + "\n")
            return False
        except tweepy.errors.TooManyRequests as e:
            logging.error(f"Error posting tweet: 429 Too Many Requests. {e}")
            logging.warning("Rate limit exceeded. Waiting 15 minutes is recommended.")
            return False
        except Exception as e:
            logging.error(f"Error posting tweet: {e}")
            import traceback
            logging.error(traceback.format_exc())
            return False
