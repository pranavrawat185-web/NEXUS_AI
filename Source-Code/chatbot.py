from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)

def chat_with_ai(prompt):

    try:
        response = client.models.generate_content(
            model="models/gemini-3-flash-preview",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Error:\n\n{e}"