def build_query(
    requirements: dict,
):

    return f"""
Feature:
{requirements.get("feature", "")}

Acceptance Criteria:
{' '.join(requirements.get('acceptance_criteria', []))}

Validation:
{' '.join(requirements.get('validation_rules', []))}

API:
{' '.join(requirements.get('api_requirements', []))}
"""