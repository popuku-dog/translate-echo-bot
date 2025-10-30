import os
import json
from jinja2 import Template
from cerebras.cloud.sdk import Cerebras
from pydantic import BaseModel, Field


client = Cerebras(
    # This is the default and can be omitted
    api_key=os.environ.get("CEREBRAS_API_KEY"),
    max_retries=10000,
)


class TranslatedText(BaseModel):
    original_text: str = Field(..., description="The original text to be translated")
    translated_text: str = Field(..., description="The translated text")


def get_prompt(user_input: str, to_lang: str) -> str:
    with open("prompts/translate.j2", "r") as f:
        prompt_template = Template(f.read())
    return prompt_template.render(user_input=user_input, to_lang=to_lang)


def generate_response(user_input: str, to_lang):
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": get_prompt(user_input, to_lang)}],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "translated_text",
                "strict": True,
                "schema": TranslatedText.model_json_schema(),
            },
        },
        model=os.getenv("MODEL"),
        max_completion_tokens=20000,
        reasoning_effort="low",
        temperature=0.7,
        top_p=0.8,
    )
    return response


def parse_response(response):
    return TranslatedText(**json.loads(response.choices[0].message.content))


if __name__ == "__main__":
    test_input = "WTF? This is crazy!"
    target_language = "Traditional Chinese"
    result = generate_response(test_input, target_language)
    json_result = parse_response(result)
    print("Original Text:", json_result.original_text)
    print("Translated Text:", json_result.translated_text)
