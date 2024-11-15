import streamlit as st
import os
import time  
from langchain_groq import ChatGroq
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
load_dotenv()

## load the groq and Google API

groq_api_key = os.getenv("GROQ_API_KEY")

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")


st.title("Gemma Model Document QA Chatbot")

llm = ChatGroq(
    groq_api_key = groq_api_key,
    model_name="gemma-7b-it"
)

# print(llm)

prompt = ChatPromptTemplate.from_template(
    """
    Answer the question based on the provided context only. Please Provide the most accurate response based on the question
    <context>
    {context}
    <context>
    Question: {input}

    """
)

def vector_embedding():
    if "vectors" not in st.session_state:
        st.session_state.embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        st.session_state.loader = PyPDFDirectoryLoader("./data")  # Data Ingestion step 
        st.session_state.docs = st.session_state.loader.load()  # Loading Documents
        st.session_state.text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        st.session_state.final_docs = st.session_state.text_splitter.split_documents(st.session_state.docs)
        st.session_state.vectors = FAISS.from_documents(st.session_state.final_docs, st.session_state.embeddings)


prompt_QA = st.text_input("Enter your queries from the docs")

if st.button("Creating Vectorstore"):
    vector_embedding()
    st.write("Vector Store DB is created!!")

if prompt_QA:
    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = st.session_state.vectors.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever, document_chain)
    start = time.process_time()
    response = retrieval_chain.invoke({"input":prompt_QA})
    print("Response time : ", time.process_time() - start)
    st.write(response['answer'])


    with st.expander("Document Similarity Search:"):
        for i, doc in enumerate(response["context"]):
            st.write(doc.page_content)
            st.write("---------------")






