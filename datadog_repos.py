# 1. Call the URL (sorted by updated, 10 per page)
# 2. Check it worked: if the status isn't 200, print a friendly message and stop
# 3. Convert the response to a list of repos (.json())
# 4. For each repo, print: full_name, language, updated_at
#    - if language is missing (None), show "Unknown"
# 5. Count how many repos use each language, e.g. Go: 4, Python: 3
# 6. Print a short summary line for the AE
import requests
import json
import os
url = 'https://api.github.com/orgs/DataDog/repos'
token = os.getenv("GITHUB_TOKEN")
headers = {'Authorization': f'token {token}'}
params = {'sort': 'updated', 'per_page': 10}
def get_repos():
    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
       raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
    return response.json()

def print_repo_info(repos):
    language_count = {}
    for repo in repos:
        full_name = repo.get('full_name', 'Unknown')
        language = repo.get('language', 'Unknown')
        updated_at = repo.get('updated_at', 'Unknown')

        print(f"Name: {full_name}, Language: {language}, Updated: {updated_at}")

        if language in language_count:
            language_count[language] += 1
        else:
            language_count[language] = 1

    print("\nLanguage Summary:")
    for lang, count in language_count.items():
        print(f"{lang}: {count}")

if __name__ == "__main__":
    try:
        repos = get_repos()
        print_repo_info(repos)
    except Exception as e:
        print(f"An error occurred: {e}")