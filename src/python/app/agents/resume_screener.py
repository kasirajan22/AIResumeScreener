from openai import OpenAI

import os 
from dotenv import load_dotenv
from app.utils.prompts import EXTRACT_CANDIDATE_DETAILS

# load environment variables from .env file
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI API client
openai = OpenAI(api_key=OPENAI_API_KEY)

def extract_resume_data(resume_data):
    prompt = EXTRACT_CANDIDATE_DETAILS.format(resume_text=resume_data)
    response = openai.chat.completions.create(
        model="gpt-4.1-nano",
        messages=[
            {
                "role": "system", "content":prompt,
            }
        ]
    )
    print("Response from OpenAI:", response.choices[0].message.content)
    return response.choices[0].message.content
