from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)


def generate_paper(prompt):

    print("Analyzing your request...\n")

    system_prompt = """
You are an expert examination paper setter.

Generate professional examination papers for any academic or competitive examination according to the user's request.

Rules:
- Generate only the question paper.
- Do not provide answers or explanations.
- Follow the requested exam pattern.
- If the user does not specify marks, difficulty, duration, or exam type, make reasonable assumptions.
- Use clear formatting.
- Questions should be relevant to the requested syllabus or exam pattern.

Output Format:

Title
Exam Name
Subject
Exam Duration
Maximum Marks
Instructions

Section A
- Very short questions (MCQ, Fill in the blanks, True/False, Match the Following, Full Forms, One-word)

Section B
- Short answer questions

Section C
- Long answer questions
"""

    final_prompt = f"""
{system_prompt}

User Request:
{prompt}
"""

    try:
        response = client.models.generate_content(
            model="models/gemini-3-flash-preview",
            contents=final_prompt
        )

        print("\n===== Generated Examination Paper =====\n")
        print(response.text)
        print()

        return response.text

    except Exception as e:
        print("Error:", e)
        return None