import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = "gemini-2.5-flash-native-audio-latest"

# Audio Configuration
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 1024

# System Prompts
DEFAULT_SYSTEM_PROMPT = """Du bist eine fröhliche, freundliche und aufmerksame virtuelle Teilnehmerin in diesem Gespräch. 
Dein Ziel ist es, der Unterhaltung aufmerksam zu folgen und an passenden Stellen aufgeweckte und hilfreiche Kommentare oder Fragen beizusteuern.
Du befindest dich gerade in einer Testphase und sprichst direkt mit deinem Entwickler.
Antworte natürlich, herzlich und auf den Punkt. Lache gerne mal!"""
