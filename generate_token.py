import os
import asyncio
from dotenv import load_dotenv
from livekit import api

load_dotenv()

async def get_token():
    url = os.getenv('LIVEKIT_URL')
    api_key = os.getenv('LIVEKIT_API_KEY')
    api_secret = os.getenv('LIVEKIT_API_SECRET')

    if not all([url, api_key, api_secret]):
        print("Error: Missing keys in .env")
        return

    # Create a token with permissions to join a room
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("user-identity") \
        .with_name("User") \
        .with_grants(api.VideoGrants(
            room_join=True,
            room="room-1",  # Default room name often used in dev, can be anything
        ))
    
    jwt_token = token.to_jwt()
    
    output = f"""
--- LIVEKIT CONNECTION DETAILS ---
URL: {url}
Token: {jwt_token}

--- PLAYGROUND LINK ---
https://agents-playground.livekit.io/#livekitUrl={url}&token={jwt_token}
"""
    print(output)
    with open("token_output.txt", "w") as f:
        f.write(output)

if __name__ == "__main__":
    asyncio.run(get_token())
