# server/ai_utils.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# HF_TOKEN = os.getenv("HF_TOKEN")
HF_TOKEN = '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'
# API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-large"
API_URL = "https://api-inference.huggingface.co/models/google/gemma-7b"
# API_URL = "https://api-inference.huggingface.co/models/gpt2"



headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

def generate_blog_title(content: str) -> str:
    prompt = f"Generate a catchy blog title for this content: {content}"
    payload = {
        "inputs": prompt,
        "parameters": {"max_new_tokens": 20, "temperature": 0.7}
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()
    generated = response.json()

    if isinstance(generated, list):
        return generated[0]['generated_text'].strip()
    return "Could not generate title"
