import asyncio
import base64
from google import genai
from config import GEMINI_API_KEY, MODEL_ID, DEFAULT_SYSTEM_PROMPT

class GeminiAgent:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.session = None

    async def connect(self):
        config = {"system_instruction": DEFAULT_SYSTEM_PROMPT}
        self.session = self.client.aio.live.connect(model=MODEL_ID, config=config)

    async def send_audio(self, audio_data):
        if self.session:
            # audio_data is expected to be bytes (int16)
            encoded_audio = base64.b64encode(audio_data).decode("utf-8")
            await self.session.send(input={"inline_data": {"data": encoded_audio, "mime_type": "audio/pcm;rate=16000"}}, end_of_turn=False)

    async def receive_audio_loop(self, audio_handler):
        async for message in self.session.receive():
            if message.server_content and message.server_content.model_turn:
                for part in message.server_content.model_turn.parts:
                    if part.inline_data:
                        audio_handler.put_output(part.inline_data.data)
                    if part.text:
                        print(f"Agent: {part.text}")
            if message.server_content and message.server_content.turn_complete:
                 pass

    async def run_local(self, audio_handler):
        async with self.client.aio.live.connect(model=MODEL_ID, config={"system_instruction": DEFAULT_SYSTEM_PROMPT}) as session:
            self.session = session
            print("Connected to Gemini Live API. Start speaking...")
            
            # Start receiving loop
            receive_task = asyncio.create_task(self.receive_audio_loop(audio_handler))
            
            # Streaming input loop
            try:
                while True:
                    chunk = audio_handler.get_input()
                    if chunk is not None:
                        # encoded_chunk = base64.b64encode(chunk.tobytes()).decode("utf-8")
                        # The SDK might actually accept bytes directly if formatted correctly, 
                        # but base64 is safer across different versions.
                        await self.send_audio(chunk.tobytes())
                    await asyncio.sleep(0.01)
            except Exception as e:
                print(f"Error in streaming: {e}")
            finally:
                receive_task.cancel()
