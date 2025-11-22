import os
import tweepy
import requests
import tempfile
from dotenv import load_dotenv

load_dotenv()

consumer_key = os.getenv("CONSUMER_KEY")
consumer_secret = os.getenv("CONSUMER_SECRET")
access_token = os.getenv("ACCESS_TOKEN")
access_token_secret = os.getenv("ACCESS_TOKEN_SECRET")

print("Testing Image Upload...")

try:
    # Authenticate v1.1 for media upload
    auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
    auth.set_access_token(access_token, access_token_secret)
    api = tweepy.API(auth)
    
    # Authenticate v2 for posting
    client = tweepy.Client(
        consumer_key=consumer_key,
        consumer_secret=consumer_secret,
        access_token=access_token,
        access_token_secret=access_token_secret
    )

    # Download a sample image
    image_url = "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png"
    print(f"Downloading sample image from {image_url}...")
    
    response = requests.get(image_url)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as temp:
        temp.write(response.content)
        temp_path = temp.name

    print(f"Uploading media from {temp_path}...")
    media = api.media_upload(filename=temp_path)
    print(f"Media ID: {media.media_id}")

    print("Posting tweet with media...")
    client.create_tweet(text="Test tweet with image from Agent", media_ids=[media.media_id])
    print("SUCCESS! Tweet posted.")

except Exception as e:
    print(f"ERROR: {e}")
