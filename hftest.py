import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()  # Looks for .env in current directory

client = InferenceClient(
    provider="novita",
    api_key=os.environ["HF_TOKEN"],
)

completion = client.chat.completions.create(
    # model="zai-org/GLM-4.5",
    model="deepseek-ai/DeepSeek-R1",
    messages=[
        {
            "role": "user",
            "content": "What is the capital of India?"
        }
    ],
)

print(completion.choices[0].message)