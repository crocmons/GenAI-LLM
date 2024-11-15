import json
import os
import sys
import boto3
import streamlit as st

from langchain_community.embeddings import BedrockEmbeddings
from langchain_community.llms import Bedrock

import numpy as np
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFDirectoryLoader

from langchain_community.vectorstores import FAISS

from langchain.prompts import PromptTemplate

from langchain.chains import RetrievalQA

import utils.transport
import utils.session
bedrock = boto3.client(service_name="bedrock-runtime")

bedrock_embeddings = BedrockEmbeddings(model_id='cohere.embed-english-v3', client=bedrock)

def data_ingestion():
    loader = PyPDFDirectoryLoader("pdf")
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    docs = text_splitter.split_documents(documents)
    return docs


# vector embedding

def get_vector_store(documents):
    vector_store = FAISS.from_documents(
        documents,
        bedrock_embeddings
    )
    vector_store.save_local('faiss_index')

def get_claude_llm():
    llm = Bedrock(
        model_id='anthropic.claude-3-sonnet-20240229-v1:0', client=bedrock,
        model_kwargs={
            'maxTokens': 2000
        }  )    
    return llm

def get_llama3_llm():
    llm = Bedrock(
        model_id='meta.llama3-8b-instruct-v1:0', client=bedrock,
        model_kwargs={
            'max_gen_len': 1000
        }  )    
    return llm


prompt_temp = """
Human: Use the following pieces of context to provide a concise answer to the question at the end but uses atleast summarize with 250 words with detailed explanations. If you don't know the answer, just say that you don't know, don't try to make up an answer.
<context>
{context}
</context>

Question: {question}

Assistant:

"""
prompt = PromptTemplate(
    template = prompt_temp, input_variables=["context", "question"]
)


def get_response_llm(llm, vectorstore, query):
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type ='stuff',
        retriever = vectorstore.as_retriever(
            search_type='similarity',
            search_kwargs={'k':3}
        ),
        return_source_documents = True,
        chain_type_kwargs = {"prompt":prompt}
    )

    answer = qa({"query":query})
    return answer['result']


def main():
    st.set_page_config("Rag Chat App")
    st.header("Rag App with AWS Bedrock model")

    user_qa = st.text_input("Ask your pdf query here")

    with st.sidebar:
        st.title("Update or Create Vector Store:")

        if st.button("Vector Updated"):
            with st.spinner("Processing..."):
                docs = data_ingestion()
                get_vector_store(docs)
                st.success("Successfully!")


    if st.button("llama3 output"):
        with st.spinner("Processing..."):
            faiss_index = FAISS.load_local("faiss_index", bedrock_embeddings, allow_dangerous_deserialization=True)
            llm = get_llama3_llm()

            st.write(get_response_llm(llm, faiss_index, user_qa))
            st.success("Done")

if __name__ == "__main__":
    main()            