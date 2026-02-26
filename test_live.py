import os
import asyncio
from dotenv import load_dotenv
from google import genai

load_dotenv()

async def main():
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    print("Testing client.aio.live.connect...")
    try:
        async with client.aio.live.connect(model="gemini-2.0-flash", config={"system_instruction": "You are a helpful assistant."}) as session:
            print("Successfully connected!")
            await session.send(input="Hello", end_of_turn=True)
            async for message in session.receive():
                if message.server_content and message.server_content.model_turn:
                    for part in message.server_content.model_turn.parts:
                        if part.text:
                            print(f"Reply: {part.text}")
                break
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
