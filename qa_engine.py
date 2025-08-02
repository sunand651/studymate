import openai
import os

# Set your OpenAI API key (or use environment variable)
openai.api_key = os.getenv("OPENAI_API_KEY")  # Or hardcode it: openai.api_key = "your-key-here"

def ask_model(question, context):
    prompt = f"""You are a helpful assistant. Use the following context to answer the question in a detailed and informative way.

Context:
{context}

Question: {question}

Answer:"""

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # Or "gpt-4" if you have access
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=600,
    )

    return response['choices'][0]['message']['content'].strip()
