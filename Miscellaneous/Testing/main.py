import openai
import os

openai.api_key = os.environ["OPENAI_API_KEY"]

def generate_ai(prompt):
    response = openai.Completion.create(
        engine="davinci-codex",
        prompt=prompt,
        max_tokens=1024,
        n=1,
        stop=None,
        temperature=0.5,
    )

    return response.choices[0].text

prompt = "Write a Python script that writes AI's"
generated_code = generate_ai(prompt)

print(generated_code)