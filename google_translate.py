from google.cloud import translate
from enums import language_code_map
import os


def translate_text(text: str, target_language: str):
    """
    Translates text into the target language.

    Args:
        text: The text to translate.
        project_id: Your Google Cloud project ID.
        target_language: The language code to translate to (e.g., "en", "es", "fr").
    """
    client = translate.TranslationServiceClient()

    project_id = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
    location = "global"
    parent = f"projects/{project_id}/locations/{location}"

    # Make the API request
    response = client.translate_text(
        parent=parent,
        contents=[text],
        mime_type="text/plain",  # Can also be "text/html"
        source_language_code=None,  # Auto-detects source language
        target_language_code=language_code_map[target_language],
    )

    # Parse and return the translation
    for translation in response.translations:
        return translation.translated_text
