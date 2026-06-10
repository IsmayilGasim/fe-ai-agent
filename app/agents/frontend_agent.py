from app.services.jira_service import jira_service
from app.services.confluence_service import confluence_service
from app.services.llm_service import llm_service
from app.rag.retriever import retriever

class FrontendAgent:

    async def run(self, context: str):

        # jira = jira_service.get_task(jira_key)
        # confluence = confluence_service.get_page("123")

        # related_code = retriever.search(jira["summary"])

        prompt = f'''
You are a senior frontend engineer.



DOCUMENTATTION:
{context}



Rules:
- react-hook-form
- zod
- no any
- feature based structure

Generate React code.
'''

        code = llm_service.chat(prompt)

        return {"code": code}

frontend_agent = FrontendAgent()
