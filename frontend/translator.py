from deep_translator import GoogleTranslator


def translate_to_english(text):
    try:
        return GoogleTranslator(source='auto', target='en').translate(text)
    except Exception as e:
        print(f"Translation Error: {e}")
        return text


def translate_to_tamil(text):
    try:
        return GoogleTranslator(source='auto', target='ta').translate(text)
    except Exception as e:
        print(f"Translation Error: {e}")
        return text