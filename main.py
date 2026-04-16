import threading
import sys
import random
try:
    import pyaudio
    import numpy as np
    import matplotlib.pyplot as plt
    import speech_recognition as sr
    from speech_recognition import AudioData
    import pyttsx3
except ImportError as e:
    print(f"❌Missing library: {e.name}")
    print("\n???? Install commands:")
    print("  Windows: pip install SpeechRecognition pyaudio numpy matplotlib pyttsx3")
    print("  macOS:   brew install portaudio && pip install SpeechRecognition pyaudio numpy matplotlib pyttsx3")
    sys.exit(1)

stop_event = threading.Event()

# Speech rate and volume settings
speech_rate = 150
speech_volume = 1.0

def get_samples():
    return [
        "the quick brown fox jumps over the lazy dog",
        "she sells seashells by the seashore",
        "how much wood would a woodchuck chuck",
        "peter piper picked a peck of pickled peppers",
        "i scream you scream we all scream for ice cream",
        "red lorry yellow lorry",
        "unique new york unique new york",
        "fuzzy wuzzy was a bear fuzzy wuzzy had no hair",
        "the sixth sick sheikh's sixth sheep's sick",
        "toy boat toy boat toy boat",
    ]

def get_jokes():
    return [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "I told my wife she was drawing her eyebrows too high. She looked surprised.",
        "Why can't you give Elsa a balloon? Because she'll let it go!",
        "What do you call fake spaghetti? An impasta!",
    ]

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', speech_rate)
    engine.setProperty('volume', speech_volume)
    engine.say(text)
    engine.runAndWait()

def wait_for_enter():
    input()
    stop_event.clear()
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1024)
    frames = []

def handle_command(command):
    global speech_rate, speech_volume

    if command == "speed up":
        speech_rate += 25
        speak(f"Speeding up. Rate is now {speech_rate}.")
    elif command == "slow down":
        speech_rate = max(50, speech_rate - 25)
        speak(f"Slowing down. Rate is now {speech_rate}.")
    elif command == "increase volume":
        speech_volume = min(1.0, speech_volume + 0.1)
        speak(f"Increasing volume.")
    elif command == "decrease volume":
        speech_volume = max(0.0, speech_volume - 0.1)
        speak(f"Decreasing volume.")
    elif command == "tell a joke":
        joke = random.choice(get_jokes())
        speak(joke)
    elif command == "exit":
        speak("Goodbye!")
        return False
    else:
        speak("I didn't quite catch that. Try again!")

    return True

def main():
    recognizer = sr.Recognizer()
    print("Voice assistant started. Say a command or type 'exit' to quit.")
    speak("Voice assistant started.")

    while True:
        print("\nListening...")
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
        except sr.WaitTimeoutError:
            print("No speech detected.")
            continue
        except sr.UnknownValueError:
            speak("I didn't quite catch that. Try again!")
            continue
        except sr.RequestError as e:
            print(f"Recognition error: {e}")
            continue

        if not handle_command(command):
            break

if __name__ == "__main__":
    main()