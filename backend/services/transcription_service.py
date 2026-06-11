import os
import whisper

TRANSCRIPT_DIR = "transcripts"
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)

# Whisper model load hoga sirf ek baar
model = whisper.load_model("base")


def transcribe_audio(audio_path):
    result = model.transcribe(audio_path)

    transcript = result["text"]

    filename = os.path.splitext(
        os.path.basename(audio_path)
    )[0]

    transcript_path = os.path.join(
        TRANSCRIPT_DIR,
        f"{filename}.txt"
    )

    with open(
        transcript_path,
        "w",
        encoding="utf-8"
    ) as f:
        f.write(transcript)

    return transcript, transcript_path