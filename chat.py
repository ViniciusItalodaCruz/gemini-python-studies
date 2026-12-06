from google import genai
from google.genai import types

client = genai.Client()

user_prompt = input("Prompt: ")
system_prompt = "Limit your answer to one sentence. Pretend you're a cat."

response = client.models.generate_content(
    contents=user_prompt,
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
    ),
)

print(response.text)

