import os
import sys
import json
# Add parent directory to path to import llm_utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm

def ingestion():
    print("[Pipeline] Stage 1: Ingestion")
    return {"data": [10, 20, 30, 40], "source": "sensors_v1"}

def validation(data):
    print("[Pipeline] Stage 2: Validation")
    is_valid = all(isinstance(x, (int, float)) for x in data["data"])
    return {
        "raw_data": data["data"],
        "valid": is_valid,
        "metadata": data["source"]
    }

def transformation(data):
    print("[Pipeline] Stage 3: Transformation (AI-Enhanced)")
    if not data["valid"]:
        return {"error": "Invalid data at transformation stage"}
    
    llm = get_llm()
    # Using LLM to decide on a transformation rule
    prompt = f"Given this data list: {data['raw_data']}, suggest a simple mathematical transformation (e.g., 'multiply by 10'). Reply with ONLY the transformation phrase."
    rule = llm.invoke(prompt).content.strip().lower()
    print(f"  AI Rule: {rule}")
    
    # Implementing a simple parser for the rule
    if "multiply by 10" in rule:
        transformed = [x * 10 for x in data["raw_data"]]
    else:
        transformed = [x + 5 for x in data["raw_data"]] # fallback
        
    return {
        "transformed_data": transformed,
        "applied_rule": rule
    }

def optimization(data):
    print("[Pipeline] Stage 4: Optimization (AI-Enhanced)")
    llm = get_llm()
    prompt = f"Given this transformed data: {data['transformed_data']}, calculate the total sum. Reply with ONLY the number."
    response = llm.invoke(prompt).content.strip()
    
    try:
        agg_val = int(response)
    except:
        agg_val = sum(data["transformed_data"]) # fallback
        
    return {
        "aggregated_value": agg_val,
        "optimization_status": "completed"
    }

def governance(data):
    print("[Pipeline] Stage 5: Governance")
    return {
        "approved": True,
        "final_result": data,
        "compliance_hash": "sha256:abc123pipeline"
    }

def run_pipeline():
    print("--- Running Sequential Pipeline Pattern ---")
    
    # Functional chain
    result = governance(
                optimization(
                    transformation(
                        validation(
                            ingestion()
                        )
                    )
                )
            )
    
    print("\n=== Final Pipeline Output ===")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    run_pipeline()
