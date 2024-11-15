# text generation

from fastapi import FastAPI
from transformers import pipeline
from langchain_huggingface import HuggingFaceEndpoint

import os

from dotenv import load_dotenv
load_dotenv()


# create a fastapi instances

app = FastAPI()

# initialize the text generation pipeline
pipe = pipeline("text2text-generation", model="google/flan-t5-small")

HUGGINGFACEHUB_API_TOKEN = os.getenv("HF_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-7b",
    task="text-generation",
    max_new_tokens=100,
    do_sample=False
)


@app.get("/")
def home():
    return {"message":"Hello World!"}


# get request '/generate'

@app.get("/generate")
def generate(text:str):
    # use the pipeline to generate text from given input text

    output = llm.invoke(text)

    # return the generate text in json response

    return {"output":output[0]['generated_text']}


