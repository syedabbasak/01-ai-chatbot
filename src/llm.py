from openai import OpenAI

from config import GROQ_API_KEY, MODEL_NAME


client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def get_response(user_prompt):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content