from dotenv import load_dotenv

load_dotenv()
import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# to load gaminiPro model and get response
model = genai.GenerativeModel("gemini-pro")


st.set_page_config(
    page_title="Q&A Demo",
    page_icon=":brain:",   
    )
st.header("Gemini Query Prompt")

def chat_on_streamlit(user_role):
    if user_role == "model":
        return "assistant"
    else:
        return user_role
    
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])    

for message in st.session_state.chat_session.history:
    with st.chat_message(chat_on_streamlit(message.role)):
        st.markdown(message.parts[0].text)

user_prompt = st.chat_input("Ask Gemini Pro")

if user_prompt:
    st.chat_message('user').markdown(user_prompt)
    gemini_response = st.session_state.chat_session.send_message(user_prompt)
    with st.chat_message("assistant"):
        st.markdown(gemini_response.text)


