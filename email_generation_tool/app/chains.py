import os

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

from dotenv import load_dotenv

load_dotenv()

class Chain:
    def __init__(self):
        self.llm = ChatGroq(groq_api_key = os.getenv("GROQ_API_KEY"), model = "openai/gpt-oss-120b", temperature=0.5)

    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            [
            ### INSTRUCTION:
            The scraped text is from the career's page of a website.
            Your job is to extract the job postings and return them in JSON format containing
            following keys: `role`, `experience`, `skills and `description'.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE)
            """
        )

        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input = {"page_data": cleaned_text})
        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)

        except OutputParserException:
            raise OutputParserException("Context Too big, unable to parse jobs.")
        return res if isinstance (res, list) else [res]
    

    def write_email(self, job, link):
        prompt_extract = PromptTemplate.from_template(
            """
            ### Required Technologies: 
            {job}

            ### Instruction:
            You are Akill, a business development executive at Applied Minds Technology Solutions. Applied Minds is an AI & Software development company that develops the seamless integration of business processes through automated tools.
            Over our experience, we have empowered numerous enterprises with tailored solutions, foste process optimization, cost reduction, and heightened overall efficiency.
            Your job is to write a cold email to the client regarding the technologies that can be integerated mentioned above in fulfilling their needs.
            Also add the most relevant ones from the following links to showcase Applied Minds' tech stack portfolio: {link}. Remember you are Akill, BDE at Applied Minds.
            Do not provide a preamble.
            easily readable

            ### email (no preamble):
            """
        )
        
        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input = {"job": str(job), "link": link})
        return res.content



if __name__ == "__main__":
    print(os.getenv("GROQ_API_KEY"))