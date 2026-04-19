import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language='en-in')
        print("You said:", command)
    except Exception:
        print("Say that again please...")
        return ""
    return command.lower()

def wish():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("I am your voice assistant. How can I help you?")

if __name__ == "__main__":
    wish()

    while True:
        query = take_command()

        if "time" in query:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {time}")

        elif "wikipedia" in query:
            speak("Searching Wikipedia")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak(result)

        elif "exit" in query or "stop" in query:
            speak("Goodbye")
            break
