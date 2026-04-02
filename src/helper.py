import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

# Create client
client = genai.Client(api_key=os.getenv("AIzaSyDoJqPsi2svy0F8i4RIYGd6D1IAN2ZvZrw"))

def get_completion(prompt, model="gemini-2.5-flash"):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response.text