import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")


def generate_answer(question, contexts):
    context = "\n\n".join(contexts)

    prompt = f"""
You are an AI Meeting Assistant.

Answer the question ONLY using the context below.

Context:
{context}

Question:
{question}

Answer:
"""

    response = model.generate_content(prompt)

    return response.text