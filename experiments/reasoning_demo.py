
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key is missing!")
    exit()

client = genai.Client(api_key=api_key)

print("AI Reasoning Demo")
print("-----------------")

question = input("Enter your question: ")

if not question.strip():
    print("Please enter a question.")
    exit()

prompt = f"""
Solve this question in simple words.

Show:
1. Short solution steps.
2. Final answer.

Do not show hidden internal reasoning.

Question: {question}
"""

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    print("\nAI Solution:")
    print(response.text)

except Exception as e:
    print("Error:", e)
