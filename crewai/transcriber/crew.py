import streamlit as st
import os
import base64
from pydub import AudioSegment
from openai import OpenAI
from langchain_groq import ChatGroq
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv
load_dotenv()

groq = OpenAI(
    api_key=os.environ['GROQ_API_KEY'],
    base_url='https://api.groq.com/openai/v1'
)

llm=ChatGroq(groq_api_key= os.environ['GROQ_API_KEY'],
             model_name="llama3-8b-8192")


def audio_to_base64(file):
    audio_file = open(file,'rb')
    audio_bytes = audio_file.read()
    base64_audio = base64.b64encode(audio_bytes).decode()
    return base64_audio

st.set_page_config(
    layout='wide',
    page_title='Investigation Report App'
)

st.title("Investigation Report App")

uploaded_file = st.file_uploader('Upload any MP3 file',type=['mp3'])

col1, col2 = st.columns(2)

with col1:
    if uploaded_file is not None:
        with open('uploaded_file.mp3', 'wb') as f:
            f.write(uploaded_file.getbuffer())

        base64_audio = audio_to_base64("uploaded_file.mp3")

        audio_html = f"""
            <audio controls>
                <source src='data:audio/mp3;base64, {base64_audio}' type='audio/mp3'>
                    Your browsers does not support the audio element.

            </audio>
            """

        st.subheader("Your Uploaded Audio file")    
        st.markdown(audio_html, unsafe_allow_html=True)     

        if st.button("Analyze"):
            with open('uploaded_file.mp3', 'rb') as audio_file:
                transcript = groq.audio.transcriptions.create(
                    model='whisper-large-v3',
                    file=audio_file,
                    response_format='text'
                )  

            st.success('Raw Transcription: ' + transcript)    


with col2:
    with st.spinner("Processing"):
        transcription_reader = Agent(
            role="BlackBox Transcription Reader",
            goal = "Read the transcription from Blackbox and clean the transcription and create a conversation flow.",
            backstory = "This agent specialize in reading the transcript from the blackbox and clean the transcript to create a conversation flow so it is easier to interpret.",
            verbose = True,
            allow_deligation = False,
            llm = llm
        )            
        incident_report_writer = Agent(
            role="Incident Reporter",
            goal = "Generate a detailed incident investigation report based on the transcription data.",
            backstory = "This agent specialize in creating comprehensive incident investigation reports for aviation incidents. It considers the cleaned transcription data, communication logs, and aviation protocols to provide a detailed report.",
            verbose = True,
            allow_deligation = False,
            llm = llm
        )

        clean_transcription_task = Task(
            description = "Read the transcription from the blackbox, clean it, and create a conversation flow.",
            agent = transcription_reader,
            expected_output = 'Formatted transcription as conversation.',
            inputs={'transcription': transcript}
        )

        incident_report_task = Task(
            description = "Generate a detailed incident investigation report based on the cleaned transcription",
            agent = incident_report_writer,
            expected_output = 'Detailed incident investigation report.'
        ) 

        crew = Crew(
            agents=[
                transcription_reader,
                incident_report_writer
            ],
            tasks=[
                clean_transcription_task,
                incident_report_task
            ],
            process=Process.sequential,
            verbose=2
        )

        result = crew.kickoff()
        st.subheader("Incident Report: ")    
        st.write(result)      





