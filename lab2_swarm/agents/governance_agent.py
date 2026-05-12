import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm
from lab2_swarm.context import shared_context

def governance():
    issue = shared_context.get("validation")
    print(f"[Governance Agent] Checking policy for issue: {issue}")
    
    if issue == "schema_drift_detected":
        llm = get_llm()
        prompt = f"The validation agent detected: {issue}. What is the governance policy action required? Reply with one short phrase like 'policy_review_required'."
        response = llm.invoke(prompt).content.strip().lower()
        shared_context["governance"] = response
    else:
        shared_context["governance"] = "none"
        
    return "Governance checked"
