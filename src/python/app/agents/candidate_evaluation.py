from openai import OpenAI
from dotenv import load_dotenv
import os
from app.utils.prompts import CANDIDATE_EVALUATION
import json

client = OpenAI()

def evaluate_candidate(candidate_data: dict, jd_data: dict) -> str:
    """
    Function to evaluate if a candidate is a good fit for a job description using OpenAI's GPT model.
    """
    print("Evaluating candidate...")
    prompt = CANDIDATE_EVALUATION.format(
            resume_json=candidate_data,
            jd_json=jd_data
        )
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-nano",
            messages=[
                {"role": "user", "content": prompt}
            ],
        )
        print("Response from OpenAI:", response.choices[0].message.content)
        evaluation = response.choices[0].message.content.strip()
        return evaluation
    except Exception as e:
        return {"error": str(e)}