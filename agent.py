import asyncio
from google import genai
from google.genai import types
from config import GEMINI_API_KEY, MODEL_ID, DEFAULT_SYSTEM_PROMPT

class GeminiAgent:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.session = None

    async def connect(self):
        config = {
            "system_instruction": DEFAULT_SYSTEM_PROMPT,
            "response_modalities": ['AUDIO'],
            "speech_config": {
                "voice_config": {
                    "prebuilt_voice_config": {"voice_name": "Kore"}
                }
            }
        }
        self.session = self.client.aio.live.connect(model=MODEL_ID, config=config)

    async def send_audio(self, audio_data):
        if self.session:
            await self.session.send_realtime_input(
                audio=types.Blob(
                    mime_type='audio/pcm;rate=16000',
                    data=audio_data
                )
            )


    async def receive_audio_loop(self, audio_handler):
        print("DEBUG: Entered receive_audio_loop")
        try:
            while True:
                async for message in self.session.receive():
                    # print(f"DEBUG: Received message. Turn complete: {message.server_content and message.server_content.turn_complete}")
                    if message.server_content and message.server_content.model_turn:
                        for part in message.server_content.model_turn.parts:
                            if part.inline_data:
                                audio_handler.put_output(part.inline_data.data)
                            if part.text:
                                print(f"Agent: {part.text}")
                    if message.server_content and message.server_content.turn_complete:
                         pass
        except asyncio.CancelledError:
            print("DEBUG: receive_audio_loop cancelled")
            pass
        except Exception as e:
            print(f"DEBUG: Exception in receive_audio_loop: {e}")
            import traceback
            traceback.print_exc()
        print("DEBUG: Exited receive_audio_loop")

    async def run_local(self, audio_handler):
        config = {
            "system_instruction": DEFAULT_SYSTEM_PROMPT,
            "response_modalities": ['AUDIO'],
            "speech_config": {
                "voice_config": {
                    "prebuilt_voice_config": {"voice_name": "Kore"}
                }
            }
        }
        async with self.client.aio.live.connect(model=MODEL_ID, config=config) as session:
            self.session = session
            print("Connected to Gemini Live API. Start speaking...")
            
            # Start receiving loop
            receive_task = asyncio.create_task(self.receive_audio_loop(audio_handler))
            
            # Streaming input loop
            try:
                # Get CHUNK_SIZE and CHANNELS from config.py
                from config import CHUNK_SIZE, CHANNELS
                # A chunk of silent audio (int16, stereo or mono)
                SILENCE_CHUNK = b'\x00\x00' * CHUNK_SIZE * CHANNELS 

                while True:
                    loop = asyncio.get_running_loop()
                    chunk = await loop.run_in_executor(None, audio_handler.get_input)
                    
                    if chunk is not None:
                        await self.send_audio(chunk.tobytes())
                    else:
                        await self.send_audio(SILENCE_CHUNK)
                    
                    await asyncio.sleep(0.001) # Yield to event loop
            except asyncio.CancelledError:
                pass
            except Exception as e:
                print(f"Error in streaming: {e}")
            finally:
                receive_task.cancel()
