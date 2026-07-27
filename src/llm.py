from openai import OpenAI

from config import GROQ_API_KEY, MODEL_NAME

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def get_response(messages):
    """
    Send the complete conversation to the LLM and return the assistant's reply.
    """
    response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=messages
  )

    return response.choices[0].message.content