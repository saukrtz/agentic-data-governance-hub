import os
import sys
# Add parent directory to path to import llm_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm
from lab4_hierarchical.workers import ingestion_worker, validation_worker, governance_worker

def data_supervisor():
    print("[Data Supervisor] Orchestrating data workers...")
    ingestion = ingestion_worker()
    validation = validation_worker()
    
    # AI Summary
    llm = get_llm()
    prompt = f"Summarize the data domain status: Ingestion={ingestion}, Validation={validation}. Reply with one professional sentence."
    summary = llm.invoke(prompt).content.strip()
    
    return {
        "domain": "DATA_ENGINEERING",
        "results": {"ingestion": ingestion, "validation": validation},
        "ai_summary": summary
    }

def governance_supervisor():
    print("[Governance Supervisor] Orchestrating compliance workers...")
    governance = governance_worker()
    
    # AI Summary
    llm = get_llm()
    prompt = f"Summarize the governance domain status: {governance}. Reply with one professional sentence."
    summary = llm.invoke(prompt).content.strip()
    
    return {
        "domain": "GOVERNANCE_AND_COMPLIANCE",
        "results": {"governance": governance},
        "ai_summary": summary
    }
