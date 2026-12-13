import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


# Find project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# Get API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = None

if GROQ_API_KEY:
    client = Groq(api_key=GROQ_API_KEY)


def generate_answer(question, context):

    if client is None:
        return "Error: Groq API key not found. Please check your .env file."

    if not context:
        return "Sorry, no relevant BIS information was found."

    prompt = f"""
You are BIS SAATHI, an intelligent assistant for
Indian Standards and Bureau of Indian Standards (BIS).

Answer the user's question using only the information
provided in the context.

If the answer is not available in the context,
clearly say that the information is not available
in the provided BIS documents.

Keep the answer simple, accurate and easy to understand.

Context:
{context}

User Question:
{question}

Answer:
"""

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are BIS SAATHI, a helpful BIS assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Groq API Error: {str(e)}"


if __name__ == "__main__":

    sample_context = """
    BIS stands for Bureau of Indian Standards.
    It is India's National Standards Body.
    """

    question = "What is BIS?"

    answer = generate_answer(question, sample_context)

    print("\nBIS SAATHI Answer:\n")
    print(answer)