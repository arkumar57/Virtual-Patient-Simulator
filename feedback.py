# feedback.py
from openai import OpenAI
# Import the necessary packages
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



# Get the OpenAI API key from environment variables


def generate_feedback(user_responses, scenario):
    """
    Generate AI-powered feedback based on user responses and the scenario.
    This will provide personalized feedback on the user's performance.
    """
    # Construct a prompt to give context for feedback generation
    prompt = f"""
    Scenario: {scenario['scenario']}
    
    Patient dialogue: {', '.join(scenario['patient_dialogue'])}
    
    User responses: {', '.join(user_responses)}
    
    Based on the patient's symptoms and responses, analyze how well the user handled the situation. 
    Provide constructive feedback on their questions, communication, and diagnostics.
    """

    # Request feedback from the AI
    response = client.completions.create(engine="text-davinci-003",  # You can use GPT-4 if needed
    prompt=prompt,
    max_tokens=150,
    temperature=0.7)

    feedback = response.choices[0].text.strip()

    return feedback
