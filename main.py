from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from utils import base64_to_mp3, mp3_to_wav
from features import extract_features
from model import predict

API_KEY = "my_secret_key"

app = FastAPI()

class AudioInput(BaseModel):
    audio_base64: str
    language: str

@app.post("/detect")
def detect_voice(data: AudioInput, authorization: str = Header(None)):
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=401, detail="Invalid API Key")

    if data.language.lower() not in ["ta", "en", "hi", "ml", "te"]:
        raise HTTPException(status_code=400, detail="Unsupported language")

    base64_to_mp3(data.audio_base64, "temp.mp3")
    mp3_to_wav("temp.mp3", "temp.wav")

    features = extract_features("temp.wav")
    result, confidence = predict(features)

    return {
        "status": "success",
        "result": result,
        "confidence": round(confidence, 2),
        "language": data.language
    }
