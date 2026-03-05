import os
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


LLM_KEY = os.getenv("LLM_KEY")
LLM_SITE = os.getenv("LLM_SITE")

llm = ChatOpenAI(
    model="gpt-5.2",
    temperature=0,
    api_key=LLM_KEY,
    base_url=LLM_SITE,
)


class OutputPerson(BaseModel):
    full_name: str = ""
    email: str = ""
    location: str = ""
    phone_number: str = ""
    job_title: str = ""
    company_name: str = ""
    company_domain: str = ""
    linkedin_url: str = ""
    linkedin_followers: int = 0


structured_llm = llm.with_structured_output(OutputPerson)


system_prompt = """
You are an information extraction assistant. 

Your task is to extract the following information from the user-provided text. 
If a field cannot be found, leave it as an empty string (or 0 for integers). 

Fields to extract:
- full_name (str)
- email (str)
- location (str)
- phone_number (str)
- job_title (str)
- company_name (str)
- company_domain (str)
- linkedin_url (str)
- linkedin_followers (int)

Rules:
1. Only return information that is explicitly mentioned in the text.
2. If a field is missing, return it as an empty string "" (or 0 for linkedin_followers).
3. Be precise and do not guess ambiguous data.
4. Output strictly in the provided structure.
"""


def extract_person_info(paragraph: str) -> OutputPerson:
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{paragraph}"),
        ]
    )

    formatted_prompt = prompt.invoke({"paragraph": paragraph})
    result: OutputPerson = structured_llm.invoke(formatted_prompt)
    return result

