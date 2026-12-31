import os
import sounddevice as sd

from scipy.io.wavfile import write
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()

client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)


def listen(duration: int = 5) -> str:
    """Record audio from microphone and transcribe it via ElevenLabs STT."""
    sample_rate = 16000
    audio_path = "recording.wav"

    print("Listening... Speak now!")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    print("Processing audio...")

    write(audio_path, sample_rate, audio)

    try:
        with open(audio_path, "rb") as audio_file:
            result = client.speech_to_text.convert(
                file=audio_file,
                model_id="scribe_v3"
            )
    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)

    text = (result.text or "").strip()
    print("You said:", text)

    return text


if __name__ == "__main__":
    text = listen()
    print("Final Text:", text)
