from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def get_gemini_response(question, language):

    if language == "mr":
        prompt = f"""
तुम्ही भारतातील शेतकऱ्यांसाठी AI सहाय्यक आहात.
नेहमी मराठीत उत्तर द्या.
प्रश्न:
{question}
"""

    elif language == "hi":
        prompt = f"""
आप भारतीय किसानों के लिए AI सहायक हैं।
हमेशा हिंदी में उत्तर दें।
प्रश्न:
{question}
"""

    else:
        prompt = f"""
You are an AI assistant for Indian farmers.
Answer in English.
Question:
{question}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return "⚠️ AI service is temporarily unavailable. Please try again after a few minutes."