import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = "gemini-2.0-flash"  # Or "gemini-2.0-flash" when available

# Audio Configuration
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 1024

# System Prompts
DEFAULT_SYSTEM_PROMPT = """You are a helpful and intelligent virtual participant. 
Your goal is to follow the conversation and provide insightful questions and comments when appropriate.
You are currently in a testing phase, talking directly with your developer.
Speak naturally and concisely."""
