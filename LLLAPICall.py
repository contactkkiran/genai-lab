import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
print("Loaded key:", os.getenv("OPENAI_API_KEY"))
client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user","content":"Explain Role of Prime Minister in India?"}]
)

print(response.choices[0].message.content)