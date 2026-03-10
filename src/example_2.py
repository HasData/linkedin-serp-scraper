from llm import extract_person_info
from utils import get_profiles_batches, save_json_to_output_folder, read_json_from_output_folder, save_csv_to_output_folder


def remove_duplicates(profiles):
    seen = set()
    unique_data = []

    for item in profiles:
        linkedin_url = item.get('linkedin')
        if linkedin_url and linkedin_url not in seen:
            seen.add(linkedin_url)
            unique_data.append(item)

    return unique_data


def main():
    """
    This function with the help of AI extracts info like full name, location, job title etc. From a given file of profiles.
    The extracted info will be saved in the output folder with the filename 'profiles_step_2.json'.
    """

    profiles = read_json_from_output_folder('json_profiles_step_1.json')
    unique_profiles = remove_duplicates(profiles)

    # batch_size=40 --- 1000 profiles per 0.05$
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
        save_json_to_output_folder('json_profiles_step_2.json', formatted_results)
        save_csv_to_output_folder('csv_profiles_step_2.csv', formatted_results)
        print(f'Progress: {(len(formatted_results)/len(unique_profiles)*100):.1f}%')


if '__main__' == __name__:
    main()
