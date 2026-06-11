from fastapi import APIRouter, UploadFile, File
import os
import shutil
from backend.services.audio_service import extract_audio
from backend.services.transcription_service import transcribe_audio

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_meeting(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    audio_path = None
    transcript = None
    transcript_path = None

    if file.filename.lower().endswith(".mp4"):
        audio_path = extract_audio(file_path)

        if audio_path:
            transcript, transcript_path = transcribe_audio(audio_path)

            # Latest transcript ka path save karo
            with open("latest_transcript.txt", "w", encoding="utf-8") as f:
                f.write(transcript_path)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "path": file_path,
        "audio_path": audio_path,
        "transcript_path": transcript_path,
        "transcript": transcript
    }