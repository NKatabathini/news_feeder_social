import os
import tweepy
from dotenv import load_dotenv

load_dotenv()

consumer_key = os.getenv("CONSUMER_KEY")
consumer_secret = os.getenv("CONSUMER_SECRET")
access_token = os.getenv("ACCESS_TOKEN")
access_token_secret = os.getenv("ACCESS_TOKEN_SECRET")

print("Testing X.com Credentials...")
print(f"Consumer Key: {consumer_key[:5]}..." if consumer_key else "Consumer Key: MISSING")
print(f"Access Token: {access_token[:5]}..." if access_token else "Access Token: MISSING")

try:
    client = tweepy.Client(
        consumer_key=consumer_key,
        consumer_secret=consumer_secret,
        access_token=access_token,
        access_token_secret=access_token_secret
    )
    
    me = client.get_me()
    print(f"\nSUCCESS! Authenticated as: {me.data.name} (@{me.data.username})")
    
except tweepy.errors.Unauthorized as e:
    print(f"\nERROR: 401 Unauthorized. {e}")
    print("Possible causes:")
    print("1. You regenerated tokens but didn't update .env")
    print("2. You are using Client ID/Secret instead of Consumer Key/Secret")
    print("3. Your app permissions are not set to 'Read and Write'")
except Exception as e:
    print(f"\nERROR: {e}")
