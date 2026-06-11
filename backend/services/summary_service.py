from backend.services.gemini_service import model


def generate_summary(transcript):
    prompt = f"""
You are an AI Meeting Assistant.

Analyze the following meeting transcript and provide:

1. Meeting Summary
2. Action Items
3. Key Decisions

Transcript:
{transcript}

Format:

Summary:
...

Action Items:
- ...

Key Decisions:
- ...
"""

    response = model.generate_content(prompt)

    return response.text