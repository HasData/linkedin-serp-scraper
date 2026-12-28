import os
import warnings
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


warnings.filterwarnings("ignore", category=UserWarning)
load_dotenv()


llm_model = 'gpt-6-luna'
temperature = 0
# gpt-6-luna rejects temperature=0 unless reasoning is turned off
reasoning_effort = 'none'
LLM_KEY = os.getenv("LLM_KEY")
LLM_SITE = os.getenv("LLM_SITE")


llm = ChatOpenAI(
    model=llm_model,
    temperature=temperature,
    reasoning_effort=reasoning_effort,
    api_key=LLM_KEY,
    base_url=LLM_SITE,
)


class Profile(BaseModel):
    first_name: str = Field(default="", description="First name of the person.")
    last_name: str = Field(default="", description="Last name of the person.")
    location: str = Field(default="", description="Location found from text.")
    job_title: str = Field(default="", description="Short job title description found from text.")
    company_name: str = Field(default="", description="The company that this person works at")
    linkedin_followers: int = Field(default=0, description="The follower count of this person.")
    linkedin_url: str = Field(default="", description="The linkedin url of this person.")


class ProfileList(BaseModel):
    profiles: list[Profile] = Field(default_factory=list, description="The list of all profiles found")


def extract_person_info(paragraph: str) -> ProfileList:
    system_prompt = """
    You are an information extraction assistant. 

    Your task is to extract the following information from the user-provided text. 
    If a field cannot be found, leave it as an empty string (or 0 for integers).

    Fields to extract:
    - first_name (str)
    - last_name (str)
    - location (str)
    - job_title (str)
    - company_name (str)
    - linkedin_followers (int)
    - linkedin_url (str)

    Rules:
    1. Only return information that is explicitly mentioned in the text.
    2. If a field is missing, return it as an empty string "" (or 0 for linkedin_followers).
    3. Be precise and do not guess ambiguous data.
    4. If their job title is more than 4 words, make it shorter without losing information.
    5. You have to extract every profile that I provide, don't miss anyone.
    6. Output a list of profiles strictly in the provided structure.
    """

    structured_llm = llm.with_structured_output(ProfileList)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{paragraph}"),
        ]
    )

    formatted_prompt = prompt.invoke({"paragraph": paragraph})
    result: ProfileList = structured_llm.invoke(formatted_prompt)
    return result






class Company(BaseModel):
    company_industry: str = Field(default="", description="The industry this company is involved in.")
    company_ceo: str = Field(default="", description="The CEO that runs this company.")
    company_headquarters: str = Field(default="", description="The headquarters of the company.")
    company_linkedin_url: str = Field(default="", description="The linkedin url of this company.")
    linkedin_followers: int = Field(default=0, description="The linkedin follower count of this company.")


def extract_company_info(paragraph: str) -> Company:
    system_prompt = """
    You are an information extraction assistant. 

    Your task is to extract the following information from the user-provided text. 
    If a field cannot be found, leave it as an empty string (or 0 for integers).

    Fields to extract:
    - company_industry (str)
    - company_ceo (str)
    - company_headquarters (str)
    - company_linkedin_url (str)
    - linkedin_followers (int)

    Rules:
    1. Only return information that is explicitly mentioned in the text.
    2. If a field is missing, return it as an empty string "" (or 0 for linkedin_followers).
    3. Be precise and do not guess ambiguous data.
    4. Output a information on the company in the provided structure.
    """

    structured_llm = llm.with_structured_output(Company)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{paragraph}"),
        ]
    )

    formatted_prompt = prompt.invoke({"paragraph": paragraph})
    result: Company = structured_llm.invoke(formatted_prompt)
    return result
