import os
import sys
import json
# Add parent directory to path to import llm_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm
from lab4_hierarchical.supervisors import data_supervisor, governance_supervisor

def global_coordinator():
    print("--- Starting Hierarchical Multi-Agent Orchestration ---")
    
    # Coordinate domain supervisors
    data_domain = data_supervisor()
    gov_domain = governance_supervisor()
    
    # Final Global AI Synthesis
    print("[Global Coordinator] Synthesizing final enterprise report...")
    llm = get_llm()
    prompt = (
        "As a Global Data Coordinator, provide a final executive summary for these two domains:\n"
        f"1. Data: {data_domain['ai_summary']}\n"
        f"2. Governance: {gov_domain['ai_summary']}\n"
        "Reply with a concise, professional executive summary."
    )
    executive_summary = llm.invoke(prompt).content.strip()
    
    final_report = {
        "enterprise_status": "READY_FOR_PRODUCTION",
        "domains": {
            "data": data_domain,
            "governance": gov_domain
        },
        "executive_summary": executive_summary
    }
    
    return final_report

if __name__ == "__main__":
    report = global_coordinator()
    print("\n=== Final Global Enterprise Report ===")
    print(json.dumps(report, indent=2))
