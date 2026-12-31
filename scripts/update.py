import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

load_dotenv()

client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY")
)


text="dhinka chika hullaa ri hulla hulla"

audio = client.text_to_speech.convert(
text=text,
voice_id="JBFqnCBsd6RMkjVDRZzb",
 model_id="eleven_multilingual_v2",
 output_format="mp3_44100_128")
    
play(audio)