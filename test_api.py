#!/usr/bin/env python3
"""Test ElevenLabs API key works."""
import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

api_key = os.getenv("ELEVENLABS_API_KEY")
print(f"API Key loaded: {api_key[:10]}..." if api_key else "No API key found!")

if api_key:
    client = ElevenLabs(api_key=api_key)
    # Test with a simple API call - list voices
    voices = client.voices.get_all()
    print(f"OK Connected! Found {len(voices.voices)} voices")
    for v in voices.voices[:3]:
        print(f"  - {v.name} ({v.voice_id})")
else:
    print("✗ ELEVENLABS_API_KEY not set in .env")
