
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def summarize_text(text, length, style):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Check your environment settings."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
    Summarize the following text.

    Summary length: {length}
    Summary format: {style}

    Use simple and clear language.
    Preserve the important information.

    Text:
    {text}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    summary = response.choices[0].message.content

    return summary
