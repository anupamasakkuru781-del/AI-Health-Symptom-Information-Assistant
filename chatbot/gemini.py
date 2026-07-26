"""
gemini.py

Handles communication with the Google Gemini API.
"""

import os

from dotenv import load_dotenv
from google import genai

# ---------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------

load_dotenv()

# ---------------------------------------------------
# Initialize Gemini Client
# ---------------------------------------------------

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-flash-latest"


def ask_gemini(context, question, history=None):
    """
    Generate an answer using Google Gemini.

    Parameters
    ----------
    context : str
        Retrieved document context.

    question : str
        User's question.

    history : list, optional
        Previous conversation history.
    """

    if history is None:
        history = []

    conversation = ""

    for item in history[-5:]:

        conversation += (
            f"User: {item['question']}\n"
            f"Assistant: {item['answer']}\n\n"
        )

    prompt = f"""
You are an intelligent AI assistant that answers questions ONLY using the uploaded document.

Your responsibilities:

- Answer ONLY using the provided context.
- Never invent facts.
- Never guess.
- Never use outside knowledge.
- If the answer is unavailable, reply exactly:

"I couldn't find that information in the uploaded document."

If the context contains the answer:

- Explain naturally.
- Be clear and concise.
- Use bullet points when appropriate.
- Use complete sentences.

If multiple pieces of information are found,
combine them into one complete answer.

Avoid repeating sentences.

Write professionally.

Previous Conversation:
{conversation}

Retrieved Context:
{context}

Current Question:
{question}
"""

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:

        return f"Gemini Error: {str(e)}"


def get_model_name():
    """
    Return Gemini model name.
    """

    return MODEL_NAME