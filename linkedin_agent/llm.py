from openai import OpenAI


class PostGenerator:
    def __init__(self, api_key: str, model: str) -> None:
        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing")
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate(self, topic: str) -> str:
        prompt = (
            "Write a concise LinkedIn post. "
            "Tone: credible, practical, no hype. "
            "Use 1 short hook, 2-4 body lines, 1 takeaway line, and 2-4 relevant hashtags. "
            "Keep it under 1200 characters. "
            f"Topic: {topic}"
        )

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )
        text = response.output_text.strip()
        if not text:
            raise ValueError("Model returned empty output")
        return text
