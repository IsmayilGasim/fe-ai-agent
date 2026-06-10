from fastapi import APIRouter
from app.agents.frontend_agent import frontend_agent

router = APIRouter()

@router.post('/generate')
async def generate(payload: dict):
    result = await frontend_agent.run(
        jira_key=payload['jira_key'],
        confluence_url=payload['confluence_url']
    )
    return result
