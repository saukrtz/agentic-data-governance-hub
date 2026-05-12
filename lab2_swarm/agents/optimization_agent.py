import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab1_supervisor.agents.llm_utils import get_llm
from lab2_swarm.context import shared_context

def optimize():
    gov_action = shared_context.get("governance")
    print(f"[Optimization Agent] Optimizing for governance action: {gov_action}")
    
    if gov_action and gov_action != "none":
        llm = get_llm()
        prompt = f"Governance requires: {gov_action}. What is the infrastructure optimization strategy? Reply with one short phrase like 'resource_scaled'."
        response = llm.invoke(prompt).content.strip().lower()
        shared_context["optimization"] = response
    else:
        shared_context["optimization"] = "baseline"
        
    return "Optimization completed"
