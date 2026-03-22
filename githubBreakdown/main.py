import sys
from github_client import GitHubClient


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <github_username>")
        sys.exit(1)

    username = sys.argv[1]
    client = GitHubClient()

    user = client.get_user(username)
    
    repos = client.get_repos(username)
    # for item, key in repos[0].items():
    #     print(f"{item}: {key}")
    for repo in repos:
        print(f"Name:        {repo.get('name')}")
        print(f"URL:         {repo.get('html_url')}")
        print(f"Description: {repo.get('description')}")
        print(f"Owner:       {repo.get('owner', {}).get('login')}")
        print(f"Stars:       {repo.get('stargazers_count')}")
        print(f"Watchers:    {repo.get('watchers_count')}")
        print(f"Created:     {repo.get('created_at')}")
        print(f"Updated:     {repo.get('updated_at')}")
        print(f"Pushed:      {repo.get('pushed_at')}")
        print(f"Language:    {repo.get('language')}")
        languages = client.get_languages(username, repo.get('name'))
        if languages:
            total = sum(languages.values())
            breakdown = ", ".join(f"{lang}: {round(bytes / total * 100)}%" for lang, bytes in languages.items())
            print(f"Languages:   {breakdown}")
        print("-" * 40)



"""
Important Info from get_user(username)
- login - username
- html_url - url to profile
- repos_url
"""

"""
Important Info for get_repos(username)
- name - project name
- html_url - view on github
- description - summary
- owner.login - will probably have
- stargazers_count - if greater than a certain number include
- watchers_count - if greater than a certain number include
- created_at 
- updated_at
- pushed_at
- language -> main language
/languages endpoint {python : 5000, "JavaScript": 2000 }
- 

"""



if __name__ == "__main__":
    main()
