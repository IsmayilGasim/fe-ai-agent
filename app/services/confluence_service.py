import requests
from requests.auth import HTTPBasicAuth
import json
from dotenv import load_dotenv
import os

load_dotenv()


API_TOKEN = os.getenv("CONFLUENCE_API_TOKEN")

CONFLUENCE_URL = "https://iba-dit.atlassian.net"
CONFLUENCE_EMAIL = "ismayil.gasimov3@abb-bank.az"


auth = HTTPBasicAuth(CONFLUENCE_EMAIL, API_TOKEN)
headers = {"Accept": "application/json"}


class ConfluenceService:
    def get_page(self, page_id: str):

        print('page_id: ', page_id)

        url = f"{CONFLUENCE_URL}/wiki/rest/api/content/{page_id}?expand=body.storage"

        response = requests.get(url, auth=auth, headers=headers, verify=False)

        print('confluence_response: ', response)

        html = response.json()["body"]["storage"]["value"]

        

        return html
