import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand")
        return ""

def run_assistant():
    speak("Hello, I am your AI assistant")

    while True:
        command = listen()

        if "time" in command:
            time = datetime.datetime.now().strftime("%H:%M")
            speak("Time is " + time)

        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "exit" in command:
            speak("Goodbye")
            break

        else:
            speak("Try saying time or open google")

run_assistant()
