from fastapi import FastAPI, Response
from pydantic import BaseModel
import uuid
import os
from TTS.api import TTS

app = FastAPI()

# Load model once
tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    progress_bar=False,
    gpu=False
)

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


class TTSRequest(BaseModel):
    text: str
    speaker: str | None = None
    language: str | None = "en"


@app.post("/tts")
async def generate_audio(req: TTSRequest):

    filename = f"{uuid.uuid4()}.wav"
    filepath = f"{OUTPUT_DIR}/{filename}"

    tts.tts_to_file(
        text=req.text,
        file_path=filepath,
        speaker=req.speaker,
        language=req.language
    )

    with open(filepath, "rb") as f:
        audio = f.read()

    os.remove(filepath)

    return Response(content=audio, media_type="audio/wav")
