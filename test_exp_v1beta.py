import asyncio
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def main():
    # Trying v1beta which is often the required version for Live API
    client = genai.Client(api_key=api_key, http_options={'api_version': 'v1beta'})
    model_id = "gemini-2.0-flash-exp"
    print(f"Connecting to {model_id} via v1beta...")
    try:
        async with client.aio.live.connect(model=model_id, config={}) as session:
            print("Successfully connected!")
    except Exception as e:
        print(f"Failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
