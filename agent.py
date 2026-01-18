import sys
import os
# Ensure the agent's directory is in the path for local imports (agents, tools, etc.)
base_path = os.path.dirname(os.path.abspath(__file__))
if base_path not in sys.path:
    sys.path.insert(0, base_path)

from agents.base_agent import create_orchestrator

# The ADK CLI (adk run) looks for a variable named 'root_agent' in 'agent.py'
root_agent = create_orchestrator()

if __name__ == "__main__":
    # This allows running the agent manually with 'python agent.py' 
    # as well as using 'adk run'
    print("--- Crypto Market Assistant Initialized ---")
    root_agent.run()
