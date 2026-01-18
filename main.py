from agents.base_agent import create_orchestrator

def main():
    print("--- Crypto Market Assistant Initialized ---")
    orchestrator = create_orchestrator()
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]:
            break
            
        response = orchestrator.run(user_input)
        print(f"\nAssistant: {response}")

if __name__ == "__main__":
    main()
