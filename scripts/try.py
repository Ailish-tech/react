# import subprocess
# subprocess.Popen("notepad.exe")
# import webbrowser
# webbrowser.open("https://www.youtube.com/results?search_query=context+engineering+full+course")
# import webbrowser
# from urllib.parse import quote
# url="https://www.youtube.com/results?search_query="
# query="Mr Beast"
# webbrowser.open(url+quote(query))
# print(url+quote(query))
import os
import sounddevice as sd

from scipy.io.wavfile import write
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()

client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)


def listen():

    sample_rate = 16000
    duration = 5

    print("Listening... Speak now!")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    print("Processing audio...")

    write("recording.wav", sample_rate, audio)

    with open("recording.wav", "rb") as audio_file:

        result = client.speech_to_text.convert(
            file=audio_file,
            model_id="scribe_v3"
        )

    print("You said:", result.text)

    return result.text