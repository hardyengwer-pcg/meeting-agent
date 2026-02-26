import asyncio
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def main():
    # Use v1beta as it's the standard for Live API
    client = genai.Client(api_key=api_key, http_options={'api_version': 'v1beta'})
    model_id = "gemini-2.0-flash"
    print(f"Connecting to {model_id} via v1beta...")
    try:
        # Some configs might be required
        config = {
            "response_modalities": ["AUDIO"]
        }
        async with client.aio.live.connect(model=model_id, config=config) as session:
            print("Successfully connected!")
            # Keep it open for a second to be sure
            await asyncio.sleep(1)
    except Exception as e:
        print(f"Failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
