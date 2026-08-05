import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit
import pyjokes

# Initialize voice engine (Mac)
engine = pyttsx3.init('nsss')

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def run_jarvis():
    speak("Hello! I am Jarvis. How can I help you?")
    while True:
        command = input("\n💬 You: ").lower()

        if "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")

        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date}")

        elif "who is" in command or "what is" in command:
            topic = command.replace("who is", "").replace("what is", "").strip()
            try:
                info = wikipedia.summary(topic, 1)
                speak(info)
            except:
                speak("Sorry, I couldn't find any information.")

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "search" in command:
            query = command.replace("search", "")
            pywhatkit.search(query)
            speak(f"Searching for {query}")

        elif "play" in command:
            song = command.replace("play", "")
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        elif "joke" in command:
            speak(pyjokes.get_joke())

        elif "stop" in command or "exit" in command or "quit" in command:
            speak("Goodbye! Have a great day.")
            break

        elif command.strip() == "":
            pass  # ignore empty inputs

        else:
            speak("Please type that again.")

if __name__ == "__main__":
    run_jarvis()