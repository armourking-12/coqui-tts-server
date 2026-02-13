# Coqui TTS Server

FastAPI + Coqui TTS backend for generating speech.

POST /tts

Body:
{
  "text": "Hello world",
  "language": "en"
}

Returns: WAV audio
