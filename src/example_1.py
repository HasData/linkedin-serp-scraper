from api import get_data
import json
import csv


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
    'designer',
    'developer',
    'engineer',
    'lead',
    'UI/UX',
    'UX/UI',
    'devops',
    'development',
    'engineering',
    'manager',
    'project',
    'product',
    'CTO',
    'CEO',
    'backend',
    'frontend',
    'data science',
    'data analyst',
    'quality',
    'full stack',
    'it',
]

def get_us_states_from_csv():
    with open("./../us_states.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def get_linkedin_profiles(query, pages=1):
    scraped_profiles = []
    for page_idx in range(pages):
        data = get_data(query, at_page=page_idx*10)

        if not 'organicResults' in data:
            print(f'\nNo more results found at page: {page_idx} \nFor this Query: {query}\n')
            break

        for idx, result in enumerate(data['organicResults']):
            if 'linkedin' in result['link']:
                scraped_profiles.append({
                    'title': result['title'],
                    'linkedin': result['link'],
                    'source': result['source'],
                    "snippet": result['snippet'],
                    'displayed_link': result['displayedLink'],
                })
    return scraped_profiles


def save_profiles_to_json(profiles):
    with open('./../profiles.json', 'w') as f:
        json.dump(profiles, f, indent=4)


def main():

    all_us_states = [x['State'] for x in get_us_states_from_csv()]
    combined_profiles = []
    site_to_scrape = 'site:linkedin.com/in'

    for job_title in job_titles:
        for industry in industries:
            for state in all_us_states:
                query = f'{site_to_scrape} "{job_title}" "{industry}" "{state}"'
                profiles = get_linkedin_profiles(query, pages=200)
                profiles = sorted(profiles, key=lambda x: x['linkedin'])
                combined_profiles.extend(profiles)
                if len(combined_profiles) == 200000:
                    save_profiles_to_json(combined_profiles)
                    return
                print('One state done')

    save_profiles_to_json(combined_profiles)
    print()


if __name__ == '__main__':
    main()
