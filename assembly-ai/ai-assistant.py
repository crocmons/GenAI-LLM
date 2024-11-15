import os
import streamlit as st
import assemblyai as aai
from dotenv import load_dotenv
load_dotenv()

def set_aai_key():
    aai.settings.api_key = st.session_state.input_aai_key


input = st.text_input(
    "API Key",
    key='input_aai_key',
    on_change= set_aai_key

)
"## Lecture"
"""
Enter the lecture you would like to summarize below. \
You can use a local file on your computer, a remote file \
that is publicly-available online, or a youtube video.
"""

file_type = st.radio('File type: ', ('Local file', 'Remote file', 'Youtube Link'))

if file_type == "Local file":
    uploaded_file = st.file_uploader("Choose a file")
    if uploaded_file is not None:
        f_type = uploaded_file.name.split('.')[-1]
        temp_fname = f"tmp.{f_type}"
        with open(temp_fname, "wb") as f:
            f.write(uploaded_file.read())
        uploaded_file = temp_fname    


elif file_type == "Remote file":
    f = st.text_input("Link",
                      value="",
                      placeholder="Public link to the file")
elif file_type == "Youtube Link":
    f = st.text_input("Link",
                      value="",
                      placeholder="Link to the youtube video"
                      )



value = "" if f_type == "Local file" else {""}
