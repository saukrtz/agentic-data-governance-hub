import os
import sys
# Add parent directory to path to import llm_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm
from lab2_swarm.context import shared_context

def validate():
    print("[Validation Agent] Analyzing schema...")
    llm = get_llm()
    # Simulating a schema analysis
    prompt = "Analyze the data state: 'Unexpected extra column 'tax_rate' found in sales.csv'. What is the status? Reply with 'schema_drift_detected' or 'normal'."
    response = llm.invoke(prompt).content.strip().lower()
    
    if "schema_drift_detected" in response:
        shared_context["validation"] = "schema_drift_detected"
    else:
        shared_context["validation"] = "normal"
        
    return "Validation completed"
