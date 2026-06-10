def get_confluence_page_id_from_jira_desc(url: str):
    page_id = url.split("/pages/")[1].split("/")[0]
    print(page_id)
    return page_id