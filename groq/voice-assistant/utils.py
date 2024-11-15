import os
import time
import logging
import warnings
import requests
import speech_recognition as sr
import pygame
from groq import Groq
from deepgram import (
    DeepgramClient,
    SpeakOptions
)
# import elevenlabs
# from elevenlabs.client import ElevenLabs
# from elevenlabs import VoiceSettings
from colorama import Fore, init
from dotenv import load_dotenv
load_dotenv()

warnings.filterwarnings("ignore")

# configure logging
logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

# initialize colorama
init(autoreset=True)

def record_audio(file_path):
    """
    Record audio from the microphone and save it as a WAV file.

    Args:
    file_path (str): The path to save the recorded audio file.

    """

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        logging.info("Recording Started")
        print("Recording Started..")
        audio_data = recognizer.listen(source)
        logging.info("Recording Completed")
        with open(file_path, "wb") as audio_file:
            audio_file.write(audio_data.get_wav_data())
            print(f"Audio saved to {file_path}")
            return

def play_audio(file_path):
    """
    Play the recorded audio file using Pygame.

    Args:
    file_path(str): The path to the audio file to play.

    """
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(1)
    pygame.mixer.quit()    

    

def transcribe_audio(client, audio_file_path):
    """
    Transcribe an audio file using GROQ Whisper Model.

    Args:
    client (Groq): The Groq Client.
    audio_file_path (str) : The path to the audio file to transcribe.

    Returns:
    str: The transcribed text.
    """

    with open(audio_file_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model = "whisper-large-v3",
            file= audio_file
        )
        print(f"Transcription: {transcription.text}")
        return transcription.text



def generate_response(client, chat_history):
    """
    Generate a response to the user's input using GROQ.

    Args:
    client (Groq): The GROQ client instance.
    chat_history (list): The chat history containing the conversation so far.

    Returns:
    str: The generated response text.

    """
    response = client.chat.completions.create(
        model = "llama3-70b-8192",
        messages=chat_history
    )
    print(f"AI Response: {response.choices[0].message.content}")
    return response.choices[0].message.content


def text_to_speech(deepgram, options, text, output_file_path):
    """
    Convert text to speech using Deepgram.

    Args:
    deepgram (DeepgramClient): The Deepgram client instance.
    options (SpeakOptions): The options for the speech synthesis.
    text (str): The text to convert to speech.
    output_file (str): The path to save the generated speech file.

    """

    SPEAK_OPTIONS = {
        "text":text
    }

    response = deepgram.speak.v("1").save(output_file_path, SPEAK_OPTIONS, options)

    

def delete_file(file_path):
    """
        Delete a file from the file system.

        Args:
        file_path (str): The path to the file to delete.
    """
    try:
        os.remove(file_path)
        logging.info(f"Deleted file: {file_path}")
    except FileNotFoundError:
        logging.warning(f"File not found: {file_path}")
    except PermissionError:
        logging.error(f"Permission denied when trying to delete the file: {file_path}") 
    except OSError as e:
        logging.error(f"Error deleting file: {file_path}: {e}")




def main():
    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)

    chat_history = [
        {"role":"system",
          "content":"You're a helpful assistant. Your answers need to be short and concise"
         }
    ]

    deepgram = DeepgramClient(api_key=os.getenv("DEEPGRAM_API_KEY"))

    options = SpeakOptions(
        model = "aura-luna-en",
        encoding="linear16",
        container="wav"
    )

    while True:
        try:
            record_audio('test.wav')

            user_input = transcribe_audio(client, 'test.wav')

            print(Fore.GREEN + "You said: " + user_input)

            chat_history.append({"role":"user", "content":user_input})

            response_text = generate_response(client, chat_history)
            print(Fore.CYAN + "Response: " + response_text)

            chat_history.append({"role":"assistant","content":response_text})

            time.sleep(1)
            text_to_speech(deepgram, options, response_text, 'output.wav')
            play_audio('output.wav')
        except Exception as e:
            logging.error(f"An error occurred: {e}")
            print(f"An error occurred: {e}")
            delete_file('test.wav')
            delete_file('output.mp3')
            time.sleep(1)

if __name__ == "__main__":
    main()
