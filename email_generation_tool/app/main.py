import streamlit as st
from chains import Chain
from portfolio import Portfolio
from utils import clean_text
from langchain_community.document_loaders import WebBaseLoader

def create_streamlit_app(llm, portfolio, clean_text):
    st.title("Email Generation Tool")
    url_input = st.text_input("Enter the URL for email generation: ", value= "https://in.trabajo.org/job-3814-e25994f022d03ab2b3207c998db6bd2a?utm_campaign=google_jobs_apply&utm_source=google_jobs_apply&utm_medium=organic" )
    submit_button = st.button("submit")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])
            data = clean_text(loader.load().pop().page_content)
            portfolio.load_portfolio()
            jobs = llm.extract_jobs(data)
            for job in jobs:
                skills = job.get('skills', [])
                links = portfolio.query_links(skills)
                email = llm.write_email(job, links)
                st.code(email, language= "markdown")
        except Exception as e:
            st.exception(e)
            

if __name__ == "__main__":
    chain = Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title = "Email Generation Tool")
    create_streamlit_app(chain, portfolio, clean_text)