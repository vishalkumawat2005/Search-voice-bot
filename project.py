import speech_recognition as sr
from selenium import webdriver

class VoiceAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.listen_on_mic()

    def listen_on_mic(self):
        while True:
            try:
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = self.recognizer.listen(source)

                command = self.recognizer.recognize_google(audio).lower()
                print("You said:", command)

                if command.startswith("open "):
                    website = command.replace("open ", "").strip()

                    driver = webdriver.Chrome()
                    driver.get(f"https://www.{website}.com")

            except sr.UnknownValueError:
                print("Could not understand audio")

            except Exception as e:
                print("Error:", e)

assistant = VoiceAssistant()