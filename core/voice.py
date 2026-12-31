import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

load_dotenv()

client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)


def speak(text: str) -> None:
    """Convert text to speech and play it via ElevenLabs TTS."""
    if not text or not text.strip():
        return

    audio = client.text_to_speech.convert(
        text=text,
        voice_id="JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128"  #iski jgh raw PCM
        # output_format="pcm_16000" 
    )

    play(audio) #ye blocking hai isko beech me band nhi kr skte
