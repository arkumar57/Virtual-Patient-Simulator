# main.py

from dialogue import run_dialogue
from feedback import generate_feedback

def main():
    print("Welcome to the Virtual Patient Simulator!\n")
    print("You will interact with a patient and diagnose the situation based on the symptoms.")
    print("After each scenario, you will get feedback on your responses.\n")
    
    # Run the AI-powered dialogue simulation
    scenario = run_dialogue()

    # Collect user responses
    user_responses = []  # In a real implementation, responses would be collected
    for _ in scenario['patient_dialogue']:
        user_responses.append(input("Your response: "))
    
    # Generate feedback using AI
    feedback = generate_feedback(user_responses, scenario)
    
    # Print the feedback at the end of the scenario
    print("\nAI Feedback:")
    print(feedback)

if __name__ == "__main__":
    main()
