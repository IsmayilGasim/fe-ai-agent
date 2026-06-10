import json


from app.agents import extract_requirements
from app.services.confluence_service import ConfluenceService
from app.services.jira_service import JiraService
from app.utils.find_related_code import find_related_code
from app.utils.get_confluence_page_id_from_jira_desc import (
    get_confluence_page_id_from_jira_desc,
)
from app.utils.get_jira_description import get_jira_description
from app.utils.parse_confluence import extract_ordered_content, print_content


def main():

    jira_service = JiraService()
    task_data = jira_service.get_task("PCOT-17430") #test

    task_description_url = get_jira_description(task_data)

    confluence_page_id = get_confluence_page_id_from_jira_desc(task_description_url)


    confluence_service = ConfluenceService()
    html = confluence_service.get_page(confluence_page_id)


    content = extract_ordered_content(html)
    result_content = print_content(content)


    requirements = extract_requirements.extract_requirements(result_content)

    print('requirements: ', requirements)

    related_code = find_related_code(
        requirements,
        top_k=5
    )
    print(related_code["metadatas"][0])
    


main()
