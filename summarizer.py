import ollama


def summarize_text(text, length, style):

    prompt = f"""
    Summarize the following text.

    Summary length: {length}
    Summary format: {style}

    Use simple and clear language.
    Preserve the important information.

    Text:
    {text}
    """

    response = ollama.chat(
        model="gemma2:2b", messages=[{"role": "user", "content": prompt}]
    )

    summary = response["message"]["content"]

    return summary
