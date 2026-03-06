import api
from utils import save_json_to_output_folder, save_csv_to_output_folder


industries = [
    'software',
    'agency',
    'cloud',
    'fintech',
    'e-commerce',
    'cybersecurity',
    'SaaS',
    'telecommunications',
]

job_titles = [
    'CTO',
    'CEO',
    'developer',
    'engineer',
    'lead',
]

us_states = [
    'California',
    'Colorado',
    'Florida',
    'Kansas',
    'New York',
    'Texas',
    'Utah',
]


def get_linkedin_profiles(query, pages=1):
    scraped_profiles = []
    for page_idx in range(pages):
        data = api.get_data(query, at_page=page_idx*10)

        if not 'organicResults' in data:
            break

        for result in data['organicResults']:
            scraped_profiles.append({
                'title': result.get('title', ''),
                'linkedin': result.get('link', ''),
                'source': result.get('source', ''),
                "snippet": result.get('snippet', ''),
                'displayed_link': result.get('displayedLink', ''),
            })
    return scraped_profiles


def main():
    """
    This function scrapes LinkedIn profiles of people with the given Industry, Job Title and Location
    The scraped results will be saved in the output folder with the filename 'profiles_step_1.json'.
    """

    site_to_scrape = 'site:linkedin.com/in'
    num_profiles_to_scrape = 300
    max_pages_per_query = 50

    combined_profiles = []
    for industry in industries:
        for job_title in job_titles:
            for state in us_states:
                query = f'{site_to_scrape} "{job_title}" "{industry}" "{state}"'
                profiles = get_linkedin_profiles(query, pages=max_pages_per_query)
                combined_profiles.extend(profiles)
                save_json_to_output_folder('json_profiles_step_1.json', combined_profiles)
                save_csv_to_output_folder('csv_profiles_step_1.csv', combined_profiles)

                print(f'Progress: {((len(combined_profiles) / num_profiles_to_scrape) * 100):.1f}%')

                if len(combined_profiles) >= num_profiles_to_scrape:
                    return

    save_json_to_output_folder('json_profiles_step_1.json', combined_profiles)
    save_csv_to_output_folder('csv_profiles_step_1.csv', combined_profiles)


if __name__ == '__main__':
    main()
