import openai
from config import Config
import os

def transcribe_audio(audio_path: str) -> str:
    """
    Transcribe audio file using OpenAI Whisper Model.
    """
    if not os.path.exists(audio_path):
        return "Error: Audio file not found."
    
    if not Config.OPENAI_API_KEY:
        return "Error: OpenAI API Key missing."

    client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)

    try:
        with open(audio_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file,
                response_format="text"
            )
        return transcript
    except Exception as e:
        return f"Error during transcription: {e}"
