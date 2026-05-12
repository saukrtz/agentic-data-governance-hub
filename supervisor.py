import json
from agents.ingestion_agent import ingest_data
from agents.validation_agent import validate_data
from agents.optimization_agent import optimize_pipeline
from agents.governance_agent import governance_check

def supervisor():
    print("--- Starting Agentic Data Pipeline Governance (Supervisor Pattern) ---")
    
    print("\n1. Running Ingestion Agent...")
    ingestion = ingest_data()
    print(f"Ingestion result: {ingestion}")
    
    print("\n2. Running Validation Agent...")
    validation = validate_data()
    print(f"Validation result: {validation}")
    
    print("\n3. Running Optimization Agent...")
    optimization = optimize_pipeline(validation)
    print(f"Optimization result: {optimization}")
    
    print("\n4. Running Governance Agent...")
    governance = governance_check(validation)
    print(f"Governance result: {governance}")
    
    final_report = {
        "ingestion": ingestion,
        "validation": validation,
        "optimization": optimization,
        "governance": governance
    }
    
    return final_report

if __name__ == "__main__":
    result = supervisor()
    print("\n\n=== Final Centralized Supervisor Report ===")
    print(json.dumps(result, indent=2))
