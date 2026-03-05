import os
import requests
from dotenv import load_dotenv


load_dotenv()
HAS_DATA_API_KEY = os.getenv('HAS_DATA_API_KEY')

URL = 'https://api.hasdata.com/scrape/google/serp'

HEADERS = {
    'x-api-key': HAS_DATA_API_KEY,
    'Content-Type': "application/json"
}


def get_data(q: str, at_page=1) -> dict:
    params = {
        "q": q,
        "start": at_page,
    }
    response = requests.get(url=URL, params=params, headers=HEADERS)
    response = response.json()
    return response

