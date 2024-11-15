import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

import google.generativeai as genai
from PIL import Image

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-pro-vision")


def get_response_gemini(input,img, prompt):
    res = model.generate_content([input,img[0], prompt])
    return res.text



def input_img_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        img_parts = [
            {
                "mime_type":uploaded_file.type,
                "data":bytes_data
            }
        ]

        return img_parts
    else:
        raise FileNotFoundError("No File Uploaded")
    

# make streamlit app

st.set_page_config(page_title="Data analysis report")
st.header("Data Visualization Report")

input = st.text_input("Input Prompt:", key="input")

uploaded_file = st.file_uploader("Choose an image..", type=['jpg', 'png', 'jpeg'])
image = ""

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded image", use_column_width=True)


submit = st.button("Tell me about the image and make a perfect data analysis report")

prompt = """
    You're an expert data analyst. You're going to make a data analysis report for the following image and explain every graph from that given image.By following the below format -
    1. Title of the image
    
   Data analysis report
"""

if submit:
    img_data = input_img_setup(uploaded_file)
    response = get_response_gemini(prompt, img_data, input)
    st.subheader("The Response is:")
    st.write(response)
    

