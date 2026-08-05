import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit
import pyjokes
import time

# Initialize TTS engine (Mac)
engine = pyttsx3.init('nsss')
engine.setProperty('rate', 180)  # Speaking speed

def speak(text):
    """Speak and print the given text"""
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    """Listen to user command via microphone or fallback to text input"""
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...")
            r.pause_threshold = 1
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("🧠 Recognizing...")
            command = r.recognize_google(audio)
            print(f"💬 You said: {command}\n")
            return command.lower()
    except Exception:
        # Fallback to text input if microphone is unavailable or error occurs
        try:
            command = input("\n💬 You: ").lower()
            return command
        except (KeyboardInterrupt, EOFError):
            return "exit"

def run_jarvis():
    """Main assistant loop"""
    speak("Hello! I am Jarvis. How can I help you?")
    while True:
        command = take_command()

        # Greeting
        if "hello jarvis" in command or "hey jarvis" in command or "hey jar" in command:
            speak("Hello Rijvan! How can I help you today?")

        # Time
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        # Date
        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {current_date}")

        # Wikipedia search
        elif "who is" in command or "what is" in command:
            topic = command.replace("who is", "").replace("what is", "").strip()
            try:
                info = wikipedia.summary(topic, sentences=1)
                speak(info)
            except wikipedia.DisambiguationError:
                speak("There are multiple results. Please be more specific.")
            except:
                speak("Sorry, I couldn't find any information.")

        # Open websites
        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        # Search the web
        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                pywhatkit.search(query)
                speak(f"Searching for {query}")
            else:
                speak("Please say what you want me to search for.")

        # Play songs on YouTube
        elif "play" in command:
            song = command.replace("play", "").strip()
            if song:
                speak(f"Playing {song}")
                pywhatkit.playonyt(song)
            else:
                speak("Please say the song name.")

        # Tell a joke
        elif "joke" in command:
            speak(pyjokes.get_joke())

        # Exit commands
        elif "stop" in command or "exit" in command or "quit" in command:
            speak("Goodbye! Have a great day.")
            break

        # Empty or unrecognized command
        elif command.strip() == "":
            pass  # ignore

        else:
            speak("Please say that again.")

        time.sleep(0.5)

if __name__ == "__main__":
    run_jarvis()
