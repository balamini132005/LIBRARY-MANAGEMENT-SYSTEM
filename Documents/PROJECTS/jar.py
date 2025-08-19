import speech_recognition as sr
import pyttsx3
import os
import datetime
import subprocess
import sys
import pywhatkit

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Initialize speech recognizer
recognizer = sr.Recognizer()

# Speak function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Open software
def open_software(software_name):
    if 'chrome' in software_name:
        speak('Opening Chrome...')
        program = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        subprocess.Popen([program])

    elif 'microsoft edge' in software_name or 'edge' in software_name:
        speak('Opening Microsoft Edge...')
        program = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        subprocess.Popen([program])

    elif 'play' in software_name:
        speak('Opening YouTube...')
        pywhatkit.playonyt(software_name)

    elif 'notepad' in software_name:
        speak('Opening Notepad...')
        subprocess.Popen(['notepad.exe'])

    elif 'calculator' in software_name:
        speak('Opening Calculator...')
        subprocess.Popen(['calc.exe'])

    else:
        speak(f"I couldn't find the software {software_name}")

# Close software
def close_software(software_name):
    if 'chrome' in software_name:
        speak('Closing Chrome...')
        os.system("taskkill /f /im chrome.exe")

    elif 'microsoft edge' in software_name or 'edge' in software_name:
        speak('Closing Microsoft Edge...')
        os.system("taskkill /f /im msedge.exe")

    elif 'notepad' in software_name:
        speak('Closing Notepad...')
        os.system("taskkill /f /im notepad.exe")

    elif 'calculator' in software_name:
        speak('Closing Calculator...')
        os.system("taskkill /f /im calculator.exe")

    else:
        speak(f"I couldn't find any open software named {software_name}")

# Listen for wake word
def listen_for_wake_word():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print('Listening for wake word...')
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            text = recognizer.recognize_google(audio, language='en-US').lower()
            if 'jarvis' in text:
                print('Wake word detected!')
                speak('Hi Sir, how can I help you?')
                return True
        except sr.WaitTimeoutError:
            print("Listening timed out while waiting for phrase.")
        except sr.UnknownValueError:
            print("Didn't catch that. Please say it again.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
        return False

# Command handler
def cmd():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print('Listening for command...')
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            text = recognizer.recognize_google(audio, language='en-US').lower()
            print(f'You said: {text}')
        except sr.WaitTimeoutError:
            print("Listening timed out.")
            return False
        except sr.UnknownValueError:
            print("Could not understand audio.")
            speak("Sorry, I didn't catch that.")
            return False
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return False

    # Process commands
    if 'stop' in text:
        speak('Stopping the program. Goodbye!')
        sys.exit()
    elif 'open' in text:
        software_name = text.replace('open', '').strip()
        open_software(software_name)
    elif 'close' in text:
        software_name = text.replace('close', '').strip()
        close_software(software_name)
    elif 'time' in text:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The current time is {current_time}")
    elif 'who is god' in text:
        speak('Ajitheyyy Kadavuleyy')
    elif 'what is your name' in text:
        speak('My name is Jarvis, your artificial intelligence assistant')
    else:
        speak("Sorry, I don't understand that command.")
    return True

# Main loop
while True:
    if listen_for_wake_word():
        while True:
            if not cmd():
                continue
            break
