import requests
from requests.auth import HTTPBasicAuth
import json
from dotenv import load_dotenv
import os

ATLASSIAN_URL = "https://iba-dit.atlassian.net"
CONFLUENCE_EMAIL = "ismayil.gasimov3@abb-bank.az"
API_TOKEN = os.getenv("CONFLUENCE_API_TOKEN")

auth = HTTPBasicAuth(CONFLUENCE_EMAIL, API_TOKEN)
headers = {"Accept": "application/json"}

class JiraService:
    def get_task(self, task_id: str):
        url = f"{ATLASSIAN_URL}/rest/api/3/issue/{task_id}"

        response = requests.get(url, auth=auth, headers=headers, verify=False)

        print(response.text)

        return response.text
