import asyncio
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def test(model_id):
    client = genai.Client(api_key=api_key)
    print(f"Testing {model_id}...")
    try:
        # No config at all
        async with client.aio.live.connect(model=model_id) as session:
            print(f"  SUCCESS: Connected to {model_id}")
            return True
    except Exception as e:
        print(f"  FAILED: {e}")
        return False

async def main():
    models = ["gemini-2.0-flash", "models/gemini-2.0-flash"]
    for m in models:
        if await test(m):
            break

if __name__ == "__main__":
    asyncio.run(main())
