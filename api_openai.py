import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega variáveis do arquivo .env
load_dotenv()

client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY'),
    base_url=os.getenv('OPENROUTER_BASE_URL')
)

completion = client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
        {
            "role": "system", 
            "content": "You're an expert on the history of LLMs."
        },
        {
            "role": "user",
            "content": "Tell a story about the development of Artificial Intelligence up to the invention of LLMs."
        }
    ],
    temperature=0.8,
    max_tokens=400
)

print(completion.choices[0].message.content)