import json
from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)


def parse_request(prompt):

    print("Analyzing user request...\n")

    system_prompt = """
You are an AI request analyzer.

Your task is to extract information from the user's request.

Return ONLY valid JSON.

Fields:
- exam_type
- subject
- semester
- marks
- difficulty
- duration

Rules:
- If a field is missing, return null.
- Do not explain anything.
- Do not generate a question paper.
- Return only JSON.
"""

    final_prompt = f"""
{system_prompt}

User Request:
{prompt}
"""

    response = client.models.generate_content(
        model="models/gemini-3-flash-preview",
        contents=final_prompt
    )

    parsed_data = json.loads(response.text)
    print("Extracted Data:\n")
    print(parsed_data)

    return parsed_data

