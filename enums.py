from enum import Enum


class Language(str, Enum):
    def __str__(self):
        return self.value

    ENGLISH = "english"
    SPANISH = "spanish"
    FRENCH = "french"
    GERMAN = "german"
    CHINESE_TRADITIONAL = "zhtw"
    VIETNAMESE = "vietnamese"
    JAPANESE = "japanese"
    KOREAN = "korean"
    INDONESIAN = "indonesian"
    RUSSIAN = "russian"
    ITALIAN = "italian"


language_code_map = {
    Language.ENGLISH: "en",
    Language.SPANISH: "es",
    Language.FRENCH: "fr",
    Language.GERMAN: "de",
    Language.CHINESE_TRADITIONAL: "zh-TW",
    Language.VIETNAMESE: "vi",
    Language.JAPANESE: "ja",
    Language.KOREAN: "ko",
    Language.INDONESIAN: "id",
    Language.RUSSIAN: "ru",
    Language.ITALIAN: "it",
}


class FlagEmoji(str, Enum):
    def __str__(self):
        return self.value

    ENGLISH = "🇬🇧"
    SPANISH = "🇪🇸"
    FRENCH = "🇫🇷"
    GERMAN = "🇩🇪"
    CHINESE_TRADITIONAL = "🇹🇼"
    VIETNAMESE = "🇻🇳"
    JAPANESE = "🇯🇵"
    KOREAN = "🇰🇷"
    INDONESIAN = "🇮🇩"
    RUSSIAN = "🇷🇺"
    ITALIAN = "🇮🇹"


class LanguageSetMessage(str, Enum):
    def __str__(self):
        return self.value

    ENGLISH = "Your language has been set to English."
    SPANISH = "Tu idioma ha sido establecido en español."
    FRENCH = "Votre langue a été définie sur le français."
    GERMAN = "Ihre Sprache wurde auf Deutsch eingestellt."
    CHINESE_TRADITIONAL = "您的語言已設置為繁體中文。"
    VIETNAMESE = "Ngôn ngữ của bạn đã được đặt thành Tiếng Việt."
    JAPANESE = "あなたの言語は日本語に設定されました。"
    KOREAN = "귀하의 언어가 한국어로 설정되었습니다."
    INDONESIAN = "Bahasa Anda telah diatur ke Bahasa Indonesia."
    RUSSIAN = "Ваш язык был установлен на русский."
    ITALIAN = "La tua lingua è stata impostata su italiano."


LANGUAGE_TO_FLAG = {
    Language.ENGLISH: FlagEmoji.ENGLISH,
    Language.SPANISH: FlagEmoji.SPANISH,
    Language.FRENCH: FlagEmoji.FRENCH,
    Language.GERMAN: FlagEmoji.GERMAN,
    Language.CHINESE_TRADITIONAL: FlagEmoji.CHINESE_TRADITIONAL,
    Language.VIETNAMESE: FlagEmoji.VIETNAMESE,
    Language.JAPANESE: FlagEmoji.JAPANESE,
    Language.KOREAN: FlagEmoji.KOREAN,
    Language.INDONESIAN: FlagEmoji.INDONESIAN,
    Language.RUSSIAN: FlagEmoji.RUSSIAN,
    Language.ITALIAN: FlagEmoji.ITALIAN,
}

LANGUAGE_TO_SET_MESSAGE = {
    Language.ENGLISH: LanguageSetMessage.ENGLISH,
    Language.SPANISH: LanguageSetMessage.SPANISH,
    Language.FRENCH: LanguageSetMessage.FRENCH,
    Language.GERMAN: LanguageSetMessage.GERMAN,
    Language.CHINESE_TRADITIONAL: LanguageSetMessage.CHINESE_TRADITIONAL,
    Language.VIETNAMESE: LanguageSetMessage.VIETNAMESE,
    Language.JAPANESE: LanguageSetMessage.JAPANESE,
    Language.KOREAN: LanguageSetMessage.KOREAN,
    Language.INDONESIAN: LanguageSetMessage.INDONESIAN,
    Language.RUSSIAN: LanguageSetMessage.RUSSIAN,
    Language.ITALIAN: LanguageSetMessage.ITALIAN,
}
