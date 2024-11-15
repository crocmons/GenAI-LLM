import os
import time
import speech_recognition as sr
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
client = Groq()

# Initialize the speech recognition
recognizer = sr.Recognizer()
microphone = sr.Microphone()

def recognize_audio():
    transcriptions = []
    print("Listening... Press Ctrl+C to stop.")
    while True:
        try:
            with microphone as source:
                recognizer.adjust_for_ambient_noise(source)
                print("Say something...")
                audio = recognizer.record(source, duration=5)  # Record for 5 seconds

            # Save the audio to a file
            filename = f"audio_{time.time()}.m4a"
            with open(filename, "wb") as f:
                f.write(audio.get_wav_data())

            # Send the audio to Groq for transcription
            with open(filename, "rb") as file:
                transcription = client.audio.transcriptions.create(
                    file=(filename, file.read()),
                    model="distil-whisper-large-v3-en",
                    response_format="verbose_json",
                )
                transcriptions.append(transcription.text)
                print("Transcription:", transcription.text)

            time.sleep(1)  # Small delay to allow processing

        except KeyboardInterrupt:
            print("Stopping...")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

    # Optionally, print all transcriptions at the end
    print("\nAll Transcriptions:")
    for i, text in enumerate(transcriptions):
        print(f"Conversation {i+1}: {text}")

if __name__ == "__main__":
    recognize_audio()