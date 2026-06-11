from fastapi import APIRouter
from backend.services.summary_service import generate_summary

router = APIRouter()


@router.get("/summary")
def summary():

    # Latest transcript ka path read karo
    with open("latest_transcript.txt", "r", encoding="utf-8") as f:
        transcript_path = f.read().strip()

    # Us transcript ko open karo
    with open(transcript_path, "r", encoding="utf-8") as f:
        transcript = f.read()

    result = generate_summary(transcript)

    return {
        "summary": result
    }