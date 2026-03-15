import asyncio
from translator_pkg.module_gtrans3 import TransLate, LangDetect, CodeLang, LanguageList


async def main():
    text = "Добрий день"

    print("=== TransLate ===")
    print(await TransLate(text, "auto", "it"))

    print("\n=== LangDetect ===")
    print(await LangDetect(text, "all"))

    print("\n=== CodeLang ===")
    print(await CodeLang("italian"))
    print(await CodeLang("it"))

    print("\n=== LanguageList ===")
    print(await LanguageList("screen", "Добрий день"))


asyncio.run(main())