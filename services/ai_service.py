import google.generativeai as genai


genai.configure(
    api_key="AQ.Ab8RN6LQt8J5stbd-sAHYVI3CIHnd6vqwbhQ5GW74JkLvuSUmA"
)


model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def ask_ai_service(message):

    response = model.generate_content(
        message
    )

    return response.text