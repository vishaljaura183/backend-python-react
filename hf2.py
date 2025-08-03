from huggingface_hub import InferenceClient
import json
import requests

from dotenv import load_dotenv
import os

load_dotenv()  # Looks for .env in current directory

HF_TOKEN = os.getenv('HF_TOKEN')

import os
import requests

API_URL = "https://router.huggingface.co/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {os.environ['HF_TOKEN']}",
}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

response = query({
    "messages": [
        {
            "role": "user",
            "content": "What is the capital of France?"
        }
    ],
    "model": "zai-org/GLM-4.5:novita"
})

print(response["choices"][0]["message"])


# repo_id = 'Qwen/Qwen3-30B-A3B-Instruct-2507'

# llmClient = InferenceClient(
#     model=repo_id,
#     timeout=120
# )

# def callLLM(inference_client: InferenceClient, prompt: str):
#     resp = inference_client.post(
#         json = {
#         "inputs": prompt,
#         "parameters": {"max_new_tokens": 200},
#         "task": "text_generation"
#         },
#     )
#     return json.loads(resp.decode())[0]["generated_text"]

# msg = "What is the name of capital of India"
# response = callLLM(llmClient, msg)
# print(response)


