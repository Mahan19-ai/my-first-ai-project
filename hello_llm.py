
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

response = client.chat.completions.create(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain what is API testing."
        }
    ],
    temperature=0.2,
    max_tokens=100
)

print(response.choices[0].message.content)
print(response.usage)
