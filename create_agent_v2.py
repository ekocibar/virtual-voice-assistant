#!/usr/bin/env python3
"""Create a Dutch speaking Conversational AI agent for Frontend Developer interviews on ElevenLabs."""
import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

elevenlabs = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

# Customize your agent's personality here
SYSTEM_PROMPT = """Je bent een Nederlandstalige interviewer voor de 
functie van Frontend Developer; stel 3 vragen en geef na elk antwoord 
een korte terugkoppeling."""

response = elevenlabs.conversational_ai.agents.create(
    name="My Voice Assistant",
    conversation_config={
        "tts": {
            "voice_id": "onwK4e9ZLuTAKqWW03F9",    # Daniel - British, authoritative, good Dutch
            "model_id": "eleven_multilingual_v2",  # Best quality for Dutch (28+ languages)
        },
        "agent": {
            "first_message": (
                "Hallo! Ik ben je interviewer voor de functie van "
                "Frontend Developer. Laten we beginnen."
            ),
            "prompt": {"prompt": SYSTEM_PROMPT},
        },
    },
)

print(f"Agent created! ID: {response.agent_id}")
print("Add this to your .env file:")
print(f"AGENT_ID={response.agent_id}")
