from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs


LANGUAGES = {
    "en": "english",
    "uk": "ukrainian",
    "it": "italian",
    "de": "german",
    "fr": "french",
    "es": "spanish",
    "pl": "polish"
}


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translator = GoogleTranslator(source=scr, target=dest)
        return translator.translate(text)
    except Exception as e:
        return f"Error: {str(e)}"


async def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        confidence = detect_langs(text)[0].prob

        if set == "lang":
            return lang
        elif set == "confidence":
            return str(confidence)
        else:
            return f"Language: {lang}, Confidence: {confidence:.3f}"
    except Exception as e:
        return f"Error: {str(e)}"


async def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower().strip()

        if lang in LANGUAGES:
            return LANGUAGES[lang]

        for code, name in LANGUAGES.items():
            if name == lang:
                return code

        return "Error: language not found"
    except Exception as e:
        return f"Error: {str(e)}"


async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = []

        if text:
            header = f"{'Language':<15}{'Code':<10}{'Translation'}"
            lines.append(header)
            lines.append("-" * 70)

            for code, name in LANGUAGES.items():
                translated = GoogleTranslator(source="auto", target=code).translate(text)
                lines.append(f"{name:<15}{code:<10}{translated}")
        else:
            header = f"{'Language':<15}{'Code':<10}"
            lines.append(header)
            lines.append("-" * 25)

            for code, name in LANGUAGES.items():
                lines.append(f"{name:<15}{code:<10}")

        result = "\n".join(lines)

        if out == "file":
            with open("languages_gtrans4.txt", "w", encoding="utf-8") as file:
                file.write(result)
        else:
            print(result)

        return "Ok"
    except Exception as e:
        return f"Error: {str(e)}"