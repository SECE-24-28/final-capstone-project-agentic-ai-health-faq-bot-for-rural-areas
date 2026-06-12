import speech_recognition as sr
from gtts import gTTS
import os


def speech_to_text():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

        return recognizer.recognize_google(audio)

    except Exception as e:
        return f"Error: {str(e)}"


def text_to_speech(text, language="en"):
    try:
        tts = gTTS(text=text, lang=language)

        audio_file = "response.mp3"
        tts.save(audio_file)

        os.system(f"start {audio_file}")

    except Exception as e:
        print(f"TTS Error: {e}")