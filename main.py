import asyncio
import sys
from audio import AudioHandler
from agent import GeminiAgent
from config import GEMINI_API_KEY

async def main():
    if not GEMINI_API_KEY:
        print("Error: GEMINI_API_KEY not found in .env file.")
        print("Please create a .env file with GEMINI_API_KEY=your_key_here")
        return

    audio_handler = AudioHandler()
    agent = GeminiAgent()

    try:
        audio_handler.start()
        await agent.run_local(audio_handler)
    except KeyboardInterrupt:
        print("\nStopping...")
    except Exception as e:
        import traceback
        with open("error.txt", "w", encoding="utf-8") as f:
            f.write(traceback.format_exc())
            f.write(f"\nAn error occurred: {e}")
        print(f"An error occurred: {e}")
    finally:
        audio_handler.stop()

if __name__ == "__main__":
    asyncio.run(main())
