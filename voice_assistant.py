#!/usr/bin/env python3
"""Run a real-time voice conversation with your ElevenLabs agent."""
import os
import signal
import sys
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

load_dotenv()

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not AGENT_ID:
    print("ERROR: AGENT_ID not set in .env")
    print("Run 'python create_agent.py' first to create an agent.")
    sys.exit(1)

if not API_KEY:
    print("ERROR: ELEVENLABS_API_KEY not set in .env")
    sys.exit(1)

elevenlabs = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    elevenlabs,
    AGENT_ID,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=lambda r: print(f"Agent: {r}"),
    callback_agent_response_correction=lambda orig, corr: print(f"Agent (corrected): {orig} -> {corr}"),
    callback_user_transcript=lambda t: print(f"You: {t}"),
)

def handle_exit(sig, frame):
    print("\nEnding conversation...")
    conversation.end_session()
    sys.exit(0)

signal.signal(signal.SIGINT, handle_exit)

print("Starting voice conversation... (Ctrl+C to end)")
print("Speak into your microphone when ready.\n")

conversation.start_session()
conversation_id = conversation.wait_for_session_end()

print(f"\nConversation ended. ID: {conversation_id}")
