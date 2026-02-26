import asyncio
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def try_model(m, api_version):
    client = genai.Client(api_key=api_key, http_options={'api_version': api_version})
    try:
        async with client.aio.live.connect(model=m) as _:
            return True, None
    except Exception as e:
        return False, str(e)

async def main():
    models = [
        "gemini-2.0-flash-exp",
        "gemini-2.0-flash",
        "gemini-2.5-flash",
    ]
    api_versions = ['v1alpha']
    for m in models:
        for v in api_versions:
            print(f"\nTrying {m} with {v}...")
            success, err = await try_model(m, v)
            if success:
                print(f"SUCCESS: {m} with {v}")
                return
            else:
                print(f"FAILED: {err}")

asyncio.run(main())
