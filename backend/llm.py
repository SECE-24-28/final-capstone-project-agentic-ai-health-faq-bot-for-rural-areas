import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")

def ask_llm(question: str) -> str:
    response = model.generate_content(question)
    return response.text

# Test
if __name__ == "__main__":
    question = "What are the symptoms of dengue?"
    answer = ask_llm(question)
    print(answer)