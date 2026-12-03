"""
Voice "call" agent (free, development version).

Reads questions from questions_answers.json, asks each one out loud,
listens to the spoken answer, and saves everything back to the same file:

    "answers": {"<question>": "<answer>"}

For now the "call" happens on this PC: the speakers ask, the microphone listens.
Later, only speak() and listen() need to change to use a real calling service.
"""

import json
from pathlib import Path

import pyttsx3                    # free, offline text-to-speech
import speech_recognition as sr   # free speech-to-text

JSON_FILE = Path(__file__).resolve().parent / "questions_answers.json"
LANGUAGE = "en-IN"   # use "hi-IN" for Hindi
TRIES = 2            # how many times to ask if no answer is heard


def speak(text):
    """Say text out loud."""
    print(f"Agent: {text}")
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def listen():
    """Listen on the microphone and return what was said ("" if nothing)."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=20)
            return recognizer.recognize_google(audio, language=LANGUAGE)
        except sr.WaitTimeoutError:       # nobody spoke
            return ""
        except sr.UnknownValueError:      # spoke, but not understood
            return ""
        except sr.RequestError as e:      # no internet / service problem
            print(f"Speech service error: {e}")
            return ""


def ask(question):
    """Ask one question, retrying if no answer is heard."""
    for attempt in range(TRIES):
        speak(question if attempt == 0 else "Sorry, I didn't catch that. " + question)
        answer = listen()
        if answer:
            print(f"User: {answer}\n")
            return answer
    print("User: (no answer)\n")
    return "no answer"


def main():
    with open(JSON_FILE, encoding="utf-8") as f:
        data = json.load(f)

    answers = {}
    speak("Hello, this is Awaazify. I have a few questions for you.")

    for key, question in data["questions"].items():
        answers[question] = ask(question)

    speak("Thank you for your time. Goodbye.")

    data["answers"] = answers
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Saved answers to {JSON_FILE}")


if __name__ == "__main__":
    main()
