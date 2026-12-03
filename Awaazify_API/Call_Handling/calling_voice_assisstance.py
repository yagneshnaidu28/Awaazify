from datetime import datetime
from pathlib import Path

import speech_recognition as sr

OUTPUT_FILE = Path(__file__).resolve().parent / "responses.txt"
LANGUAGE = "en-IN"  # use "hi-IN" for Hindi


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Speak now...")
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
    print("Recognizing...")
    return recognizer.recognize_google(audio, language=LANGUAGE)


def save(text):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {text}\n")


def main():
    try:
        text = listen()
    except sr.WaitTimeoutError:
        print("No speech heard.")
        return
    except sr.UnknownValueError:
        print("Could not understand the audio.")
        return
    except sr.RequestError as e:
        print(f"Speech service error (check internet): {e}")
        return

    save(text)
    print(f"You said: {text}")
    print(f"Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
