import streamlit as st
import google.generativeai as genai
import PyPDF2 as pdf
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def get_gemini_response(input):
    response = model.generate_content(input)
    return response.text

def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in range(len(reader.pages)):
        page = reader.pages[page]
        text += str(page.extract_text())
    return text 



prompt = """
Hey Act Like a skilled or very experience ATS(Application Tracking System)
with a deep understanding of tech field,software engineering,full stack developer,data science ,data analyst
and big data engineer. Your task is to evaluate the resume based on the given job description.
You must consider the job market is very competitive and you should provide 
best assistance for improving thr resumes. Assign the percentage Matching based 
on Jd and
the missing keywords with high accuracy
resume:{text}
description:{jd}

I want the response in one single string having the structure
{{"JD Match":"%","MissingKeywords:[]","Profile Summary":""}}

and then make a perfect resume for that person for that particular job description {jd}, which is given in the input field, also taking all the information of that person on his/her uploaded resume then make a perfect resume which aligns with job description.

### Improved Resume:
"""


st.title("Build Resume with ATS-Tracker System")
st.text("Improve Your Resume ATS")
jd = st.text_area("Paste Your Job Description")
uploaded_file = st.file_uploader("Upload Your Resume", type="pdf", help="Please upload it in pdf format")

submit = st.button("Submit")



if submit:
    if uploaded_file is not None:
        text = input_pdf_text(uploaded_file)
        response = get_gemini_response(prompt)
        st.subheader("The Repsonse is")
        st.write(response)

