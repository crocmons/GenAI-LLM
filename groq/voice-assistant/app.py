import os
import time
import logging
import warnings
import requests
import speech_recognition as sr
import pygame
import streamlit as st
from groq import Groq
from deepgram import (
    DeepgramClient,
    SpeakOptions
)
from colorama import Fore, init
from dotenv import load_dotenv

load_dotenv()
warnings.filterwarnings("ignore")

# configure logging
logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

# initialize colorama
init(autoreset=True)

def record_audio(file_path):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        logging.info("Recording Started")
        st.write("Recording Started..")
        audio_data = recognizer.listen(source)
        logging.info("Recording Completed")
        with open(file_path, "wb") as audio_file:
            audio_file.write(audio_data.get_wav_data())
            st.write(f"Audio saved to {file_path}")

def play_audio(file_path):
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(1)
    pygame.mixer.quit()

def transcribe_audio(client, audio_file_path):
    """
    Transcribe an audio file using Groq's Whisper model.

    Args:
    client (Groq): The Groq Client.
    audio_file_path (str): The path to the audio file to transcribe.

    Returns:
    str: The transcribed text.
    """
    with open(audio_file_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model = "whisper-large-v3",
            file=audio_file
        )
        st.write(f"Transcription: {transcription.text}")
        return transcription.text

def generate_response(client, chat_history):
    response = client.chat.completions.create(
        model = "llama3-70b-8192",
        messages=chat_history
    )
    st.write(f"AI Response: {response.choices[0].message.content}")
    return response.choices[0].message.content

def text_to_speech(deepgram, options, text, output_file_path):
    """
    Convert text to speech using Groq TTS model and save it to a file.

    Args:
    client(Groq):The Groq client.
    text(str): The text to convert to speech.
    output_file_path (str): The path to save the generated speech audio file.
    """
    SPEAK_OPTIONS = {
        "text": text
    }
    deepgram.speak.v("1").save(output_file_path, SPEAK_OPTIONS, options)
    st.write(f"Text to Speech saved to {output_file_path}")

def delete_file(file_path):
    try:
        os.remove(file_path)
        logging.info(f"Deleted file: {file_path}")
        st.write(f"Deleted file: {file_path}")
    except FileNotFoundError:
        logging.warning(f"File not found: {file_path}")
        st.write(f"File not found: {file_path}")
    except PermissionError:
        logging.error(f"Permission denied when trying to delete the file: {file_path}")
        st.write(f"Permission denied: {file_path}")
    except OSError as e:
        logging.error(f"Error deleting file: {file_path}: {e}")
        st.write(f"Error deleting file: {file_path}: {e}")

def main():
    st.title("Voice Assistant")
    st.write("Press the button below to start recording your question.")

    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)

    deepgram = DeepgramClient(api_key=os.getenv("DEEPGRAM_API_KEY"))

    options = SpeakOptions(
        model="aura-luna-en",
        encoding="linear16",
        container="wav"
    )

    if st.button("Record"):
        while True:
            try:
                record_audio('test.wav')
                user_input = transcribe_audio(client, 'test.wav')
                st.write(Fore.GREEN + "You said: " + user_input)

                chat_history = [
                    {"role": "system",
                    "content": "You're a helpful assistant. Your answers need to be short and concise"
                    },
                    {"role": "user", "content": user_input}
                ]

                response_text = generate_response(client, chat_history)
                st.write(Fore.CYAN + "Response: " + response_text)

                chat_history.append({"role": "assistant", "content": response_text})

                time.sleep(1)
                text_to_speech(deepgram, options, response_text, 'output.wav')
                play_audio('output.wav')
            except Exception as e:
                logging.error(f"An error occurred: {e}")
                st.write(f"An error occurred: {e}")
                delete_file('test.wav')
                delete_file('output.wav')
                time.sleep(1)

if __name__ == "__main__":
    main()
