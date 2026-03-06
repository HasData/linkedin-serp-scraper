import os
from dotenv import load_dotenv
from llm import extract_person_info
from utils import get_unique_profiles, get_profiles_batches, write_json_from_output_folder


load_dotenv()

HAS_DATA_API_KEY = os.getenv('HAS_DATA_API_KEY')
URL = 'https://api.hasdata.com/scrape/google/serp'
HEADERS = {
    'x-api-key': HAS_DATA_API_KEY,
    'Content-Type': "application/json"
}


def main():
    unique_profiles = get_unique_profiles()
    profiles_batches = get_profiles_batches(unique_profiles, batch_size=40)
    formatted_results = []

    for batch in profiles_batches:
        llm_input = 'Extract the profile of everyone here:\n\n'
        for idx, profile in enumerate(batch):
            llm_input += f'\nInformation from google on person {idx+1}:\n'
            llm_input += f"{profile['title']}\n"
            llm_input += f"LinkedIn URL: {profile['linkedin']}\n"
            llm_input += f"{profile['source']}\n"
            llm_input += f"{profile['snippet']}\n"
            llm_input += f"{profile['displayed_link']}\n"
        llm_extracted_info = extract_person_info(llm_input).model_dump()
        formatted_results.extend(llm_extracted_info['profiles'])
        write_json_from_output_folder('profiles_step_2.json', formatted_results)
        print(f'LLM Progress: {(len(formatted_results)/len(unique_profiles)*100):.1f}%')

if '__main__' == __name__:
    main()
