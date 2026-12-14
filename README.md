# Virtual Voice Assistant with ElevenLabs

A real-time conversational voice assistant using ElevenLabs Conversational AI (ElevenAgents).

## Demo

![Dutch Frontend Developer Interviewer Demo](demo.mp4)

*Short demo of the Dutch Frontend Developer interviewer agent*

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt

# Linux audio deps (for pyaudio):
sudo apt-get update && sudo apt-get install -y libportaudio2 libportaudiocpp0 portaudio19-dev

# macOS:
brew install portaudio
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env and add your ELEVENLABS_API_KEY
# Get one at: https://elevenlabs.io/app/api/api-keys?quickstart=true
```

### 3. Create your agent
**Option A — English (low latency):**
```bash
python create_agent.py
```

**Option B — Dutch (multilingual):**
```bash
python create_agent_v2.py
```

Both create an agent on ElevenLabs and print an `AGENT_ID`. Add it to your `.env`:
```
AGENT_ID=your_generated_agent_id
```

### 4. Run the voice assistant
```bash
python voice_assistant.py
```
Speak into your microphone. Press `Ctrl+C` to end.

## Project Structure

| File | Purpose |
|------|---------|
| `create_agent.py` | Creates a conversational agent (English, Flash v2.5, low latency) |
| `create_agent_v2.py` | Creates a **Dutch-speaking** agent (Daniel voice, Multilingual v2) |
| `voice_assistant.py` | Runs real-time voice conversation |
| `requirements.txt` | Python dependencies |
| `.env` | Your API keys (not committed) |
| `.env.example` | Template for environment variables |

## Customization

Edit `create_agent.py` (English) or `create_agent_v2.py` (Dutch) to change:
- **Voice**: Pick any voice from ElevenLabs
- **Model**: `eleven_flash_v2_5` (fastest), `eleven_turbo_v2_5`, or `eleven_multilingual_v2`
- **Personality**: Modify `SYSTEM_PROMPT`
- **First message**: Change the greeting

### Key differences

| Setting | `create_agent.py` | `create_agent_v2.py` |
|---------|-------------------|----------------------|
| Language | English | **Dutch** |
| Voice | Sarah (female) | **Daniel** (male, British) |
| Model | `eleven_flash_v2_5` | **`eleven_multilingual_v2`** |
| Latency | ~75ms | ~400ms |
| Use case | General purpose | Dutch interview |

## Features

- Real-time voice conversation with interruption handling
- Automatic speech-to-text and text-to-speech
- Conversation transcripts printed to console

## Troubleshooting

**No audio input/output**: Install PortAudio (see step 1)

**Agent not found**: Verify `AGENT_ID` in `.env` matches the created agent

**Authentication error**: Verify `ELEVENLABS_API_KEY` is correct
