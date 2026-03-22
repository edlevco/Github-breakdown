import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.github.com"


class GitHubClient:
    def __init__(self):
        token = os.getenv("GITHUB_PAT")
        if not token:
            raise ValueError("GITHUB_PAT not set in .env")
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def _get(self, path, params=None):
        response = self.session.get(f"{BASE_URL}{path}", params=params)
        response.raise_for_status()
        return response.json()

    def get_user(self, username):
        return self._get(f"/users/{username}")

    def get_repos(self, username):
        repos = []
        page = 1
        while True:
            page_data = self._get(
                f"/users/{username}/repos",
                params={"per_page": 100, "page": page, "sort": "updated"},
            )
            if not page_data:
                break
            repos.extend(page_data)
            if len(page_data) < 100:
                break
            page += 1
        return repos

    def get_languages(self, username, repo_name):
        return self._get(f"/repos/{username}/{repo_name}/languages")

    def get_recent_events(self, username, pages=1):
        events = []
        for page in range(1, pages + 1):
            page_data = self._get(
                f"/users/{username}/events/public",
                params={"per_page": 30, "page": page},
            )
            if not page_data:
                break
            events.extend(page_data)
        return events
