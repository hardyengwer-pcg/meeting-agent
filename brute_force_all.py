import asyncio
import os
from dotenv import load_dotenv
from google import genai
import google.genai.errors as errors

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

async def test_combination(model_id, version):
    client = genai.Client(api_key=api_key, http_options={'api_version': version})
    try:
        async with client.aio.live.connect(model=model_id, config={}) as session:
            return True, None
    except Exception as e:
        return False, str(e)

async def main():
    with open("models.txt", "r") as f:
        models = [line.strip() for line in f if line.strip()]
    
    versions = ["v1alpha", "v1beta", "v1"]
    
    print(f"Testing {len(models)} models across {len(versions)} API versions...")
    
    results = []
    for m in models:
        for v in versions:
            print(f"Trying {m} | {v} ...", end=" ", flush=True)
            success, err = await test_combination(m, v)
            if success:
                print("SUCCESS!")
                results.append(f"SUCCESS: {m} | {v}")
                # Log success to a file immediately
                with open("found_model.txt", "a") as out:
                    out.write(f"{m} | {v}\n")
            else:
                # print("failed")
                pass
    
    if not results:
        print("\nNo working combinations found.")
    else:
        print("\nWorking combinations:")
        for r in results:
            print(r)

if __name__ == "__main__":
    asyncio.run(main())
