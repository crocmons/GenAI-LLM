import streamlit as st
from chains import Chain
from portfolio import Portfolio
from utils import clean_text
from langchain_community.document_loaders import WebBaseLoader


def create_app(llm, portfolio, clean_text):

    st.title("Cold Email Generator")

    url_input = st.text_input("Enter the URL of the page you want to email", value="https://www.linkedin.com/jobs/view/4038932202/?alternateChannel=search&refId=cU2jxsiJM9AkB9GXPepOxQ%3D%3D&trackingId=JKAsdO1vOMzdTzQdwObbMA%3D%3D")

    submit_button = st.button("Generate Email")

    if submit_button:
        try:
            loader = WebBaseLoader(url_input)
            data = clean_text(loader.load().pop().page_content)
            portfolio.load_portfolio()
            jobs = llm.extract_jobs(data)
            for job in jobs:
                skills = job.get('skills',[])
                links = portfolio.query_links(skills)
                email = llm.write_email(job, links)
                st.code(email,language='markdown')
        except Exception as e:
            st.error(f'An error occurred:{e}')        

if __name__ == "__main__":
    chain = Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="📧")
    create_app(chain, portfolio, clean_text)
