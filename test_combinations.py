import asyncio
import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def test_connection(model_id, api_version):
    print(f"Testing Model: {model_id} | API Version: {api_version}")
    client = genai.Client(api_key=api_key, http_options={'api_version': api_version})
    try:
        async with client.aio.live.connect(model=model_id, config={}) as session:
            print(f"  SUCCESS: Connected to {model_id} via {api_version}")
            return True
    except Exception as e:
        print(f"  FAILED: {str(e)[:100]}...")
        return False

async def main():
    if not api_key:
        print("Error: GEMINI_API_KEY not found.")
        return

    models = [
        "gemini-2.0-flash-exp",
        "gemini-2.0-flash",
        "gemini-2.0-flash-001",
        "gemini-2.5-flash", 
    ]
    api_versions = ["v1alpha", "v1beta", "v1"]

    for m in models:
        for v in api_versions:
            if await test_connection(m, v):
                print(f"\nFound working combination: Model={m}, Version={v}")
                # Optional: Write to a file for easy reading
                with open("working_config.txt", "w") as f:
                    f.write(f"MODEL_ID={m}\nAPI_VERSION={v}\n")
                return

if __name__ == "__main__":
    asyncio.run(main())
