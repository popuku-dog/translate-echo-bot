# Requirements:
# pip install linebot-sdk fastapi uvicorn googletrans==4.0.0-rc1

import fastapi
from fastapi import Request, HTTPException, Depends
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
)
from linebot.v3.webhooks import MessageEvent, JoinEvent
from database import (
    is_group_initialized,
    set_user_lang,
    init_db,
    get_user_lang,
    get_other_users_langs,
)
from llm import generate_response, parse_response
from enums import Language, LANGUAGE_TO_FLAG, LANGUAGE_TO_SET_MESSAGE
import os
from cerebras.cloud.sdk import RateLimitError
from google_translate import translate_text

# Replace with your actual Channel Access Token and Channel Secret
CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")

app = fastapi.FastAPI()
configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)
# --- Database Setup ---
init_db()


def get_manual():
    pass


async def get_body(request: Request):
    return await request.body()


@app.post("/webhook")
def webhook(
    request: Request,
    body: bytes = Depends(get_body),
):
    signature = request.headers.get("X-Line-Signature")
    if not signature:
        raise HTTPException(status_code=400, detail="Missing signature")

    try:
        handler.handle(body.decode(), signature)
    except InvalidSignatureError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    return "OK"


@handler.add(JoinEvent)
def handle_join(event: JoinEvent):
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        if event.source.type != "group":
            return

        group_id = event.source.group_id

        if is_group_initialized(group_id):
            return

        # TODO: change other way, this needs verification
        # member_ids = line_bot_api.get_group_members_ids(group_id)
        # for member_id in member_ids.member_ids:
        #     set_user_lang(group_id, member_id, Language.NOT_INITIALIZED)


@handler.add(MessageEvent)
def handle_message(event):
    print(event)
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        if event.source.type != "group":
            return

        group_id = event.source.group_id
        user_id = event.source.user_id
        text = event.message.text.strip()
        quote_token = event.message.quote_token

        # if not is_group_initialized(group_id):
        #     return  # Not initialized or not a supported group

        if text.startswith("/lang"):
            print("Setting language command received")
            parts = text.split()
            if len(parts) != 2:
                line_bot_api.reply_message_with_http_info(
                    ReplyMessageRequest(
                        reply_token=event.reply_token,
                        messages=[
                            TextMessage(
                                text="Usage: /lang <language_code>",
                                quoteToken=quote_token,
                            )
                        ],
                    )
                )
                return
            try:
                lang_code = Language(parts[1].strip().lower())
            except ValueError:
                error_msg = (
                    f"Unsupported language code: {parts[1].strip()}\nSupported languages are:\n"
                    + "\n".join([f"  - {lang.value}" for lang in Language])
                )
                line_bot_api.reply_message_with_http_info(
                    ReplyMessageRequest(
                        reply_token=event.reply_token,
                        messages=[TextMessage(text=error_msg, quoteToken=quote_token)],
                    )
                )
                return

            set_user_lang(group_id, user_id, lang_code)

            line_bot_api.reply_message_with_http_info(
                ReplyMessageRequest(
                    reply_token=event.reply_token,
                    messages=[
                        TextMessage(
                            text=f"{LANGUAGE_TO_FLAG[lang_code]} {LANGUAGE_TO_SET_MESSAGE[lang_code]}",
                            quoteToken=quote_token,
                        )
                    ],
                )
            )
            return

        else:
            current_user_lang = get_user_lang(group_id, user_id)
            other_user_langs = get_other_users_langs(group_id, user_id)

            messages = []
            for _, lang in other_user_langs.items():
                if lang == current_user_lang:
                    continue
                try:
                    llm_response = generate_response(text, lang)
                    translation = parse_response(llm_response)
                    translated_text = translation.translated_text
                except RateLimitError:
                    print("Rate limit, trying google translate")
                    translated_text = translate_text(text, target_language=lang)

                messages.append(
                    TextMessage(
                        text=f"{LANGUAGE_TO_FLAG[Language(lang)]} {translated_text}",
                        quoteToken=quote_token,
                    )
                )

            if len(messages) > 0:
                line_bot_api.reply_message_with_http_info(
                    ReplyMessageRequest(
                        reply_token=event.reply_token, messages=messages
                    )
                )


# Run the server with: uvicorn main:app --reload (assuming this file is main.py)
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, port=5050)
