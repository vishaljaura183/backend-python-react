# server/ai_utils.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def generate_blog_title(content: str) -> str:
#     chat_completion = client.chat.completions.create(
#         model="gpt-3.5-turbo",
#         messages=[
#             {
#                 "role": "system",
#                 "content": "You are a helpful assistant that writes catchy blog titles."
#             },
#             {
#                 "role": "user",
#                 "content": f"Suggest a blog title for this content:\n{content}"
#             }
#         ],
#         temperature=0.7
#     )
#     return chat_completion.choices[0].message.content.strip()


def generate_blog_title(content: str) -> str:
    return "10 Surprising Facts About Blogging You Didn't Know"

    
