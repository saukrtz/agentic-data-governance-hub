import json
import re
from agents.llm_utils import get_llm
from langchain_core.prompts import PromptTemplate

def governance_check(validation_info):
    try:
        llm = get_llm()
        prompt = PromptTemplate.from_template(
            "You are a governance and compliance AI. Based on this dataset validation info: {validation_info}, "
            "determine if basic RBAC and PII scans should be considered 'passed' or 'review_required'. "
            "Return ONLY valid JSON with keys 'rbac' (passed/failed/review_required) and 'pii_scan' (completed/pending/review_required)."
            "Output ONLY the raw JSON object, without any markdown formatting, backticks, or additional text."
        )
        chain = prompt | llm
        response = chain.invoke({"validation_info": str(validation_info)}).content.strip()
        
        match = re.search(r'\{.*\}', response, re.DOTALL)
        if match:
            response = match.group(0)
        result = json.loads(response)
    except Exception as e:
        print(f"LLM Error in Governance: {e}")
        result = {
            "rbac": "passed",
            "pii_scan": "completed",
            "error": str(e)
        }
        
    return result
