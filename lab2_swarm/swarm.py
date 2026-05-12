from lab2_swarm.agents.validation_agent import validate
from lab2_swarm.agents.governance_agent import governance
from lab2_swarm.agents.optimization_agent import optimize
from lab2_swarm.context import shared_context
import json

def run_swarm():
    print("--- Starting Swarm Collaboration (Autonomous Pattern) ---")
    
    # Agents collaborate by writing to shared context
    validate()
    governance()
    optimize()
    
    print("\n=== Final Swarm Context (Collaborative State) ===")
    print(json.dumps(shared_context, indent=2))

if __name__ == "__main__":
    run_swarm()
