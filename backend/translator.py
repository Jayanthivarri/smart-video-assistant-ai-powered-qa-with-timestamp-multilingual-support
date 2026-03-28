from googletrans import Translator

translator = Translator()

def translate_to_english(text):
    try:
        if not text:
            return "No text to translate"

        translated = translator.translate(text, dest='en')
        return translated.text if translated else text

    except Exception:
        return text   