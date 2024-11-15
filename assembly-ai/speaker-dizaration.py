import assemblyai as aai
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("ASSEMBLYAI_API_KEY")

aai.settings.api_key = api_key

audio_url = "https://github.com/AssemblyAI-Community/audio-examples/raw/main/20230607_me_canadian_wildfires.mp3"


config = aai.TranscriptionConfig(
    speaker_labels=True
)

transcript = aai.Transcriber().transcribe(audio_url, config)

for utterance in transcript.utterances:
    print(f"Speaker {utterance.speaker}: {utterance.text}")