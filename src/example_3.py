import api
from utils import extract_emails, name_email_similarity, read_json_from_output_folder, write_json_from_output_folder


def get_person_email(term_to_search, person_first_name, person_last_name):
    response = api.get_data(term_to_search)

    most_similar_email = ''
    max_similarity_so_far = 0

    if not 'organicResults' in response:
        print(f'\nNo more results found from this query: {term_to_search} \n')
        return most_similar_email, max_similarity_so_far

    for result in response['organicResults']:
        snippet = result['snippet']
        full_name = f'{person_first_name} {person_last_name}'
        emails = extract_emails(snippet)
        for email in emails:
            score = name_email_similarity(full_name, email)
            if score > max_similarity_so_far:
                max_similarity_so_far = score
                most_similar_email = email

    return most_similar_email, max_similarity_so_far


def main():
    """
    This function extracts the email of every person in the given file.
    The extracted info will be saved in the output folder with the filename 'profiles_step_3.json'.
    """

    profiles_completed = []
    llm_profiles = read_json_from_output_folder('profiles_step_2.json')
    for llm_profile in llm_profiles:
        first_name = llm_profile['first_name']
        last_name = llm_profile['last_name']
        location = llm_profile['location']
        job_title = llm_profile['job_title']
        company_name = llm_profile['company_name']
        linkedin_followers = llm_profile['linkedin_followers']
        linkedin_url = llm_profile['linkedin_url']
        term_to_search = f'"{first_name}" "{last_name}"'
        if job_title:
            term_to_search += f' {job_title}'

        if company_name:
            term_to_search += f' {company_name}'

        term_to_search += ' email'
        email, email_confidence_score = get_person_email(term_to_search, first_name, last_name)
        profiles_completed.append({
            'first_name': first_name,
            'last_name': last_name,
            'location': location,
            'job_title': job_title,
            'email': email,
            'email_confidence_score': email_confidence_score,
            'company_name': company_name,
            'linkedin_followers': linkedin_followers,
            'linkedin_url': linkedin_url,
        })
        write_json_from_output_folder('profiles_step_3.json', profiles_completed)
        print(f'Progress: {(len(profiles_completed)/len(llm_profiles)*100):.1f}%')


if '__main__' == __name__:
    main()
