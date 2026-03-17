import speech_recognition as sr
import pyttsx3
from chatbot_model import get_bot_response

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):

    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

while True:

    try:
        with sr.Microphone() as source:

            print("Listening...")

            audio = recognizer.listen(source)

            user_text = recognizer.recognize_google(audio)

            print("You:", user_text)

            if user_text.lower() == "exit":
                break

            response = get_bot_response(user_text)

            print("Bot:", response)

            speak(response)

    except Exception as e:

        print("Error:", e)