import json
import ollama


def extract_requirements(confluence_context: str):

    print("confluence_context:", confluence_context)

    prompt = f"""
You are a Senior Business Analyst.

Analyze Jira and Confluence documentation.

CONFLUENCE:
{confluence_context}

Extract:

1. Feature name
2. User stories
3. Acceptance criteria
4. Validation rules
5. API requirements
6. UI requirements
7. Business rules

Return ONLY valid JSON.

Example:

{{
  "feature": "",
  "user_stories": [],
  "acceptance_criteria": [],
  "validation_rules": [],
  "api_requirements": [],
  "ui_requirements": [],
  "business_rules": []
}}
"""

    response = ollama.chat(
        model="llama3:latest",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    content = response["message"]["content"]

    try:
        return json.loads(content)
    except Exception:
        return {"raw_response": content}
