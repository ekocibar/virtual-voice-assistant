#!/usr/bin/env python3
"""Create a Conversational AI agent on ElevenLabs."""
import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

elevenlabs = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

# Customize your agent's personality here
SYSTEM_PROMPT = """You are a helpful, friendly virtual assistant.
Answer questions clearly and concisely.
Be conversational but professional.
If you don't know something, say so honestly."""

response = elevenlabs.conversational_ai.agents.create(
    name="My Voice Assistant",
    conversation_config={
        "tts": {
            "voice_id": "EXAVITQu4vr4xnSDxMaL",  # Sarah - mature, reassuring
            "model_id": "eleven_flash_v2",        # Low latency (~75ms)
        },
        "agent": {
            "first_message": "Hi! How can I help you today?",
            "prompt": {"prompt": SYSTEM_PROMPT},
        },
    },
)

print(f"Agent created! ID: {response.agent_id}")
print("Add this to your .env file:")
print(f"AGENT_ID={response.agent_id}")
