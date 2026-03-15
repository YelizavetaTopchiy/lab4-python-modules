import os
import json
import re
import asyncio
import importlib


def split_into_sentences(text: str) -> list[str]:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [sentence for sentence in sentences if sentence.strip()]


async def main():
    try:
        with open("config.json", "r", encoding="utf-8") as config_file:
            config = json.load(config_file)

        input_file = config.get("input_file")
        target_language = config.get("target_language")
        module_name = config.get("module")
        output_mode = config.get("output", "screen")
        sentence_count = config.get("sentence_count", 1)

        if not input_file or not target_language or not module_name:
            print("Error: invalid config file")
            return

        if not os.path.exists(input_file):
            print("Error: file not found")
            return

        full_module_name = f"translator_pkg.{module_name}"

        try:
            module = importlib.import_module(full_module_name)
        except Exception as e:
            print(f"Error: cannot import module {module_name}. {str(e)}")
            return

        TransLate = getattr(module, "TransLate", None)
        LangDetect = getattr(module, "LangDetect", None)
        CodeLang = getattr(module, "CodeLang", None)

        if not TransLate or not LangDetect or not CodeLang:
            print("Error: selected module does not contain required functions")
            return

        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()

        file_size = os.path.getsize(input_file)
        char_count = len(text)
        sentences = split_into_sentences(text)
        total_sentences = len(sentences)
        detected_language = await LangDetect(text, "lang")

        print(f"File name: {input_file}")
        print(f"File size: {file_size} bytes")
        print(f"Character count: {char_count}")
        print(f"Sentence count: {total_sentences}")
        print(f"Text language: {detected_language}")

        selected_text = " ".join(sentences[:sentence_count])

        translated_text = await TransLate(selected_text, "auto", target_language)

        if output_mode == "screen":
            language_name = await CodeLang(target_language)
            print(f"\nTarget language: {language_name}")
            print(f"Module used: {module_name}")
            print("Translated text:")
            print(translated_text)

        elif output_mode == "file":
            output_file = input_file.rsplit(".", 1)[0] + f"_{target_language}.txt"
            with open(output_file, "w", encoding="utf-8") as file:
                file.write(translated_text)
            print("Ok")

        else:
            print("Error: invalid output mode")

    except Exception as e:
        print(f"Error: {str(e)}")


asyncio.run(main())