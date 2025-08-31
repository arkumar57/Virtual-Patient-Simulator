# dialogue.py

from scenario import generate_scenario

def run_dialogue():
    # Generate a dynamic patient scenario using AI
    scenario = generate_scenario()
    
    print(f"\nScenario: {scenario['scenario']}\n")
    print("Patient: " + scenario['patient_dialogue'][0])  # Initial dialogue
    user_input = input("Your response: ")

    # Interaction loop
    for idx, patient_line in enumerate(scenario['patient_dialogue'][1:], 1):
        print(f"Patient: {patient_line}")
        user_input = input("Your response: ")

        # Ask questions if it's the patient’s turn
        if idx < len(scenario['patient_questions']):
            print(f"Patient: {scenario['patient_questions'][idx]}")
            user_input = input("Your response: ")

    return scenario
