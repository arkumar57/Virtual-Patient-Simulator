

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Set up the OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_scenario():
    # Instructions to generate a medical scenario with the desired format (Scenario and Patient Dialogue)
    instructions = """
    Generate a medical scenario involving a patient visiting a doctor. 
    The scenario should include two main parts:
    
    1. Scenario description: 
        - Describe the patient's symptoms, medical history, and any relevant background information.
        - This section should be labeled 'Scenario:' and provide context for the patient’s health condition.
    
    2. Patient dialogue: 
        - The dialogue should contain statements the patient would make related to the symptoms (e.g., "I feel pain in my chest").
        - This section should be labeled 'Patient dialogue:'.
        - Do not include any questions from the doctor; only the patient's statements.
    """
    
    # Provide context for the model along with the instructions
    context = """
    Scenario: a medical student is trying to learn to communicate with patients and have to create different scenarios of patient visting them
    """

    # Use client.responses.create to generate the scenario
    response = client.responses.create(
        model="gpt-4",  # You can use other models like "gpt-3.5-turbo" if needed
        instructions=instructions,
        input=context  # The input provides the context for the scenario
    )

    scenario_text = response.output_text.strip()

    return parse_scenario(scenario_text)

def parse_scenario(scenario_text):
    """
    Parse the raw text from the AI to separate scenario description and patient dialogue.
    The response should have 'Scenario:' and 'Patient dialogue:' sections.
    """
    # Split the response into parts based on 'Scenario:' and 'Patient dialogue:'
    parts = scenario_text.split('Patient dialogue:')
    
    # Check if the format contains both sections
    if len(parts) < 2:
        print("Error: The response format is incorrect. 'Patient dialogue:' section is missing.")
        return {}

    # Extract the scenario description and patient dialogue
    scenario_description = parts[0].strip()
    patient_dialogue = parts[1].strip().split('\n')  # Split dialogue into individual lines

    return {
        'scenario': scenario_description,
        'patient_dialogue': patient_dialogue
    }
