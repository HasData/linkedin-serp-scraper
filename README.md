![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Requests](https://img.shields.io/badge/requests-enabled-2ea44f)
![dotenv](https://img.shields.io/badge/config-.env-orange)

# Draft 2
# Extract LinkedIn profiles from Google SERP API
[![HasData_bannner](assets/banner.png)](https://hasdata.com/?utm_source=github&utm_medium=repo&utm_campaign=extract-emails-from-google-search)

Companion code for a YouTube video showing how to find publicly visible LinkedIn profiles from Google search with the [HasData Google SERP API](https://hasdata.com/apis/google-serp-api?utm_source=github&utm_medium=repo&utm_campaign=extract-emails-from-google-search).

> Lightweight tutorial project: query Google SERP data, extract LinkedIn profiles, emails, location etc. From search results, and rank the best match for a person.

[![Watch the video](assets/youtube-preview.png)](https://www.youtube.com/watch?v=fxk54eeCjzQ)

This repository includes small Python examples for:

- extracting every LinkedIn profile found in search results
- extracting their full name, email, job title and location with the help of AI
- processing a CSV file with fresh leads containing all the information we extracted

## Quick Start

```bash
pip install -r requirements.txt
```

Create `.env`
use LLM_SITE is only if you're using an LLM aggregator
```env
HASDATA_API_KEY=your_api_key_here
LLM_KEY=your_llm_key_here
LLM_SITE=your_llm_site_here
```

Run the batch example:

```bash
python src/example_1.py
```

## What This Project Does

The scripts build a Google-style search query from a person's name, company, and the word `email`, send that query to the HasData SERP API, and scan returned snippets for email addresses.

For matching mode, the project also compares the discovered email addresses with the target person's name and returns the closest candidate.

## Workflow

```text
Edit this
       |
       v
don't forget to change this
       |
       v
Return all matches or best match
```

## Project Structure

```text
extract-emails-from-google-search/
|-- src/
    |-- api.py 
    |-- example_1.py 
    |-- example_2.py 
    |-- example_3.py 
    |-- llm.py 
    |-- utils.py 
|-- .env
|-- .gitignore
|-- banner.png
|-- LICENSE
|-- README.md
|-- requirements.txt
|-- us_states.csv
|-- youtube-preview.png
```

## Requirements

- Python 3.10+
- A HasData API key
- A LLM API key

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create `.env` in the project root,
LLM_SITE is only if you're using an LLM aggregator
```env
HASDATA_API_KEY=your_api_key_here
LLM_KEY=your_llm_key_here
LLM_SITE=your_llm_site_here
```

The scripts load this variable automatically with `python-dotenv`.

## Input File

Example 1 script reads data from the states we want to scrape from `us_states.csv`.

Expected format:

```csv
"State","Abbreviation"
"Alabama","AL"
"Alaska","AK"
```

## Scripts

---
### `src/example_2.py`

The simplest example. It:

1. builds a search query for one person
2. requests Google SERP data from HasData
3. extracts every email found in the organic result snippets
4. prints the matches

Run:


```bash
python src/example_2.py
```
---
### `src/example_2.py`

Single-person matching mode. It:

1. searches for one person and company
2. extracts emails from snippets
3. scores each email against the target name
4. prints the best candidate

Run:

```bash
python src/example_2.py
```
---
### `src/example_3.py`

Batch mode for multiple people from CSV. It:

1. reads `people_info.csv`
2. searches for each person
3. finds the best matching email
4. prints the result person by person

Run:

```bash
python src/example_3.py
```
---

## How Matching Works

Matching logic lives in `utils.py`.

- `extract_emails()` finds valid email patterns in snippet text
- `name_email_similarity()` compares the email local part with the target name
- the highest similarity score wins

This is intentionally lightweight and easy to explain in a video, not a full identity-resolution system.

## Example Search Pattern

The scripts generate a query in this form:

```text
"FirstName" "LastName" CompanyName email
```

Example:

```text
"Roman" "Milyushkevich" Hasdata email
```

## Notes

- Results depend on what Google snippets expose at request time.
- This approach only finds emails that appear publicly in search snippets.
- Accuracy is limited when multiple people share similar names.
- API usage depends on your HasData account and quota.

## Why This Repo Exists

This project is meant to be extra material for a YouTube tutorial, so the code stays small, readable, and easy to follow. The focus is on demonstrating the core idea clearly rather than building a production-grade pipeline.

## Use Cases

- lead research demos
- enrichment experiments
- tutorial material for scraping and SERP parsing
- lightweight prospecting workflows

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).