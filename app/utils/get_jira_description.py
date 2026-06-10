import json
from app.utils import get_confluence_page_id_from_jira_desc


def get_jira_description(jira_json_data: str):
    print('jira_json_data: ', jira_json_data)
    jira_details = json.loads(jira_json_data)

    print('jira_details: ', jira_details['fields']['description']['content'][0]['content'][0]['attrs']['url'])

    description = jira_details['fields']['description']['content'][0]['content'][0]['attrs']['url']

    return description 