from api import get_data
from llm import extract_company_info
from utils import save_json_to_output_folder, read_json_from_output_folder, save_csv_to_output_folder


def get_company_data(query):
    scraped_data = []
    data = get_data(query)

    if not 'organicResults' in data:
        return [{
            'title': '',
            'link': '',
            'source': '',
            "snippet": '',
            'displayed_link': '',
        }]

    for idx, result in enumerate(data['organicResults']):
        scraped_data.append({
            'title': result.get('title', ''),
            'link': result.get('link', ''),
            'source': result.get('source', ''),
            "snippet": result.get('snippet', ''),
            'displayed_link': result.get('displayedLink', ''),
        })
    return scraped_data


def main():
    """
    This function with the help of AI extracts company information given a file that include a list of company names.
    The extracted info will be saved in the output folder with the filename 'companies_step_4.json'.
    """

    completed_profiles = read_json_from_output_folder('json_profiles_step_3.json')
    profiles_with_company = [x for x in completed_profiles if x["company_name"]]
    unique_company_names = []
    seen_companies = set()
    for profile in profiles_with_company:
        company_name = profile["company_name"].strip()
        if not company_name:
            continue
        company_key = company_name.lower()
        if company_key in seen_companies:
            continue
        seen_companies.add(company_key)
        unique_company_names.append(company_name)

    company_data = []

    for company_to_search in unique_company_names:

        scraped_linkedin = get_company_data(f"{company_to_search} site:linkedin.com/company")
        scraped_ceo = get_company_data(f"{company_to_search} CEO")
        scraped_headquarters = get_company_data(f"{company_to_search} headquarters")
        scraped_combined = [*scraped_linkedin, *scraped_ceo, *scraped_headquarters]

        llm_input = f"""
        Extract info on this company called "{company_to_search}", the information you scrape has to match the name of the company
        Given these google search results, extract information only on the company {company_to_search}
        Not all information or maybe none of the information is related to the company {company_to_search} only extract related info from the search results\n\n
        """

        for idx, scraped_item in enumerate(scraped_combined):
            llm_input += f'\nGoogle Search Result {idx+1}:\n'
            llm_input += f"{scraped_item['title']}\n"
            llm_input += f"Link URL: {scraped_item['link']}\n"
            llm_input += f"{scraped_item['source']}\n"
            llm_input += f"{scraped_item['snippet']}\n"
            llm_input += f"{scraped_item['displayed_link']}\n"

        llm_company_data = extract_company_info(llm_input).model_dump()

        company_data.append({
            'company_name': company_to_search,
            'company_industry': llm_company_data['company_industry'],
            'company_ceo': llm_company_data['company_ceo'],
            'company_headquarters': llm_company_data['company_headquarters'],
            'company_linkedin': llm_company_data['company_linkedin_url'],
            'linkedin_followers': llm_company_data['linkedin_followers'],
        })

        save_json_to_output_folder('json_companies_step_4.json', company_data)
        save_csv_to_output_folder('csv_companies_step_4.csv', company_data)

        print(f'Progress: {(len(company_data)/len(unique_company_names)*100):.1f}%')


if __name__ == '__main__':
    main()
