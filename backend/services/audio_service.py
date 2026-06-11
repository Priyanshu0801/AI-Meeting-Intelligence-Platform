import os
import subprocess

from click import command

AUDIO_DIR = "data/audio"
os.makedirs(AUDIO_DIR, exist_ok=True)


def extract_audio(video_path):
    filename = os.path.splitext(os.path.basename(video_path))[0]

    output_path = os.path.join(AUDIO_DIR, f"{filename}.wav")

    command = [
        "ffmpeg",
        "-i",
        video_path,
        "-vn",
        "-acodec",
        "pcm_s16le",
        "-ar",
        "16000",
        "-ac",
        "1",
        output_path,
        "-y"
    ]

    try:
        subprocess.run(command, check=True)
        return output_path

    except subprocess.CalledProcessError:
        return None