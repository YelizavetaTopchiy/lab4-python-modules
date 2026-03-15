import sys

try:
    if sys.version_info >= (3, 13):
        raise Exception("Error: googletrans 3.1.0a0 does not support Python 3.13 or higher")

    from googletrans import Translator, LANGUAGES
    translator = Translator()

except Exception as e:
    translator = None
    INIT_ERROR = str(e)
else:
    INIT_ERROR = None


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if INIT_ERROR:
            return INIT_ERROR

        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {str(e)}"


async def LangDetect(text: str, set: str = "all") -> str:
    try:
        if INIT_ERROR:
            return INIT_ERROR

        detection = translator.detect(text)
        lang = detection.lang
        confidence = detection.confidence

        if set == "lang":
            return lang
        elif set == "confidence":
            return str(confidence)
        else:
            return f"Language: {lang}, Confidence: {confidence}"
    except Exception as e:
        return f"Error: {str(e)}"


async def CodeLang(lang: str) -> str:
    try:
        if INIT_ERROR:
            return INIT_ERROR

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
        if INIT_ERROR:
            return INIT_ERROR

        lines = []

        if text:
            header = f"{'Language':<15}{'Code':<10}{'Translation'}"
            lines.append(header)
            lines.append("-" * 70)

            for code, name in LANGUAGES.items():
                translated = translator.translate(text, src="auto", dest=code).text
                lines.append(f"{name:<15}{code:<10}{translated}")
        else:
            header = f"{'Language':<15}{'Code':<10}"
            lines.append(header)
            lines.append("-" * 25)

            for code, name in LANGUAGES.items():
                lines.append(f"{name:<15}{code:<10}")

        result = "\n".join(lines)

        if out == "file":
            with open("languages_gtrans3.txt", "w", encoding="utf-8") as file:
                file.write(result)
        else:
            print(result)

        return "Ok"
    except Exception as e:
        return f"Error: {str(e)}"