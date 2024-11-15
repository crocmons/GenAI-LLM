import os
import sounddevice as sd
import numpy as np
import soundfile as sf
import time
from cartesia.tts import CartesiaTTS

# config
api_key = "846fa63f-4c8b-418a-ac10-7f1f7eee11db"
assert api_key is not None
gen_cfg = dict(model_id="upbeat-moon", data_rtype="array", output_format='fp32')

# create client
client = CartesiaTTS(api_key=api_key)

voices = client.get_voices()

def text_to_speech(voice_name, transcript, output_path):
    voice_id = voices[voice_name]["id"]
    voice = client.get_voice_embedding(voice_id=voice_id)
    # measure the time taken for the api call
    start_time = time.time()
    output = client.generate(transcript=transcript, voice=voice, stream=False, **gen_cfg)
    end_time = time.time()

    # calculate the duration
    duration = end_time - start_time
    print(f"API call took {duration:.2f} seconds")

    # extract audio data

    buffer = output["audio"]
    rate = output["sampling_rate"]

    # play audio
    sd.play(buffer,rate, blocking=True)

    # save the audio as WAV using soundfile 

    sf.write(output_path, buffer, rate, format="WAV")

    print(f"Audio saved as {output_path} ")

if __name__ == "__main__":
    voice_name = "Hannah"
    transcript = ("""

    Hello, this is a test of the Cartesia TTS system. I hope you're good ..tell me a bit more about yourself?
    
""")
    
    output_path = "output.wav"

    text_to_speech(voice_name, transcript, output_path)







