from openai import OpenAI

client = OpenAI(api_key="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")  # Replace with your key

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "Give concise answers (1-2 sentences max)."},
        {"role": "user", "content": "What is the capital of India?"}
    ],
    temperature=0.3  # Lower = more focused answers
)

# Extract just the assistant's reply
answer = response.choices[0].message.content
print(answer)  # Output: "The capital of India is New Delhi."