import tkinter as tk
from PIL import Image,ImageTk
import threading
import speech_recognition as sr        
import pyttsx3
import os
import datetime
import subprocess
import sys
import pywhatkit
import wikipedia
import pyjokes
engine=pyttsx3.init()
voices=engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)
recognizer=sr.Recognizer()
def speak(text):
    engine.say(text)
    engine.runAndWait()
root=tk.Tk()
root.title("AI VOICE ASSISTANT")
image=Image.open("C:\\Users\\Balamurugan\\OneDrive\\Pictures\\mini.jpg")
photo=ImageTk.PhotoImage(image)
image_label=tk.Label(root,image=photo)
image_label.pack()

status_label=tk.Label(root,text='initializing....',font=("italic",14))
status_label.pack()

def update_status(message):
    status_label.config(text=message)
    root.update()
    
def greet_user():
    current_hour=datetime.datetime.now().hour
    if 5<= current_hour <12:
        speak('Good morning sir')
        update_status('Good morning sir')
    elif 12<= current_hour <18:
        speak('Good afternoon sir')
        update_status('Good afternoon sir')
    else:
        speak('good night sir')
        update_status('Good night sir')
def open_software(software_name):
    try:
        if 'chrome' in software_name:
            update_status("Opening chrome....")
            speak('opening chrome....')
            program=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            subprocess.Popen([program])
        elif 'microsoft edge' in software_name:
            update_status('opening microsoft edge...')
            speak('opening microsoft edge....')
            program=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
            subprocess.Popen([program])
        elif 'notepad' in software_name:
            update_status('opening notepad....')
            speak('opening notepad....')
            subprocess.Popen(['notepad.exe'])
        elif 'calculator' in software_name:
            update_status('opening calculator....')
            speak('opening calculator....')
            subprocess.Popen(['calc.exe'])
        elif 'play' in software_name:
            b='opening youtube'
            engine.say(b)
            engine.runAndWait()
            pywhatkit.playonyt(software_name)
    
        elif 'settings' in software_name:
            update_status('opening settings....')
            speak('opening settings...')
            command = 'powershell -command "Start-Process ms-settings:"'
            subprocess.run(command, shell=True)
        elif'powerpoint' in software_name:
            update_status('opening powerpoint...')
            speak('opening powerpoint...')
            program=r"C:\Program Files\Microsoft Office\root\Office16\powerpnt.exe"
            subprocess.Popen([program])
        elif 'spotify' in software_name:
            update_status('opening spotify....')
            speak('opening spotify...')
            command = 'powershell -command "Start-Process spotify:"'
            subprocess.run(command, shell=True)
        elif 'microsoft store' in software_name:
            update_status('opening microsoft store....')
            speak('opening microsoft store....')
            command = 'powershell -command "Start-Process ms-windows-store:"'
            subprocess.run(command, shell=True)    
        elif 'gmail' in software_name:
            update_status('opening gmail....')
            speak('opening gmail....')
            command = 'powershell -command "Start-Process \'https://mail.google.com\'"'
            subprocess.run(command, shell=True)
        elif 'vlc app' in software_name:
            update_status('opening vlc player....')
            speak('opening vlc player....')
            command = 'powershell -command "Start-Process \\"C:\\Program Files\\VideoLAN\\VLC\\vlc.exe\\""'
            subprocess.run(command, shell=True)
        
        elif 'excel' in software_name:
            update_status('opening excel....')
            speak('opening excel....')
            program=r"C:\Program Files\Microsoft Office\root\Office16\excel.exe"
            subprocess.Popen([program])
        elif 'whatsapp' in software_name:
            update_status('opening whatsapp....')
            speak('opening Whatsapp....')
            command = 'powershell -command "Start-Process whatsapp:"'
            subprocess.run(command, shell=True)
        elif 'weather' in software_name:
            update_status('opening weather.....')
            speak("Opening weather.....")
        
            command = 'powershell -command "Start-Process \'https://www.weather.com\'"'
            subprocess.run(command, shell=True)

        else:
            update_status(f"I could not find the software{software_name}")
            speak(f"I could not find the software{software_name}")
    except Exception as e:
        update_status(f"Error: {e}")
def close_software(software_name):
    try:
        
        if 'chrome' in software_name:
            update_status('closing chrome....')
            speak('closing chrome....')
            os.system("taskkill /f /im chrome.exe")
        elif 'microsoft edge' in software_name:
            update_status('closing microsoft edge....')
            speak('closing microsoft edge....')
            os.system("taskkill /f /im msedge.exe")
        elif 'notepad' in software_name:
            update_status('closing notepad....')
            speak('closing notepad....') 
            os.system("taskkill /f /im notepad.exe")  
        elif 'calculator' in software_name:
            update_status('closing calculator')
            speak('closing calculator....')
            os.system("taskkill /f /im calculator.exe") 
        
        elif 'settings' in software_name:
            update_status('closing settings...')
            speak('closing settings....')
            command = 'powershell -command "Stop-Process -Name SystemSettings"'
            subprocess.run(command, shell=True)
        elif 'powerpoint' in software_name:
            update_status('closing powerpoint....')
            speak("closing powerpoint.....")
            os.system("taskkill /f /im powerpnt.exe")
        elif 'spotify' in software_name:
            update_status('closing spotify...')
            speak('closing spotify....')
            command = 'powershell -command "Stop-Process -Name Spotify"'
            subprocess.run(command, shell=True)
        
        elif 'microsoft store' in software_name:
            update_status('closing microsoft store....')
            speak('closing microsoft store....')
            command = 'powershell -command "Stop-Process -Name WinStore.App"'
            subprocess.run(command, shell=True)
        elif 'excel' in software_name:
            update_status('closing excel....')
            speak('closing excel....')
            os.system("taskkill /f /im excel.exe")
        elif 'whatsapp' in software_name:
            update_status('closing whatsapp.....')
            speak('closing whatsapp.....')
            command = 'powershell -command "Stop-Process -Name WhatsApp"'
            subprocess.run(command, shell=True)
        elif 'vlc app' in software_name:
            update_status('closing vlc media player.....')
            speak('closing vlc media player.....')
            command = 'powershell -command "Stop-Process -Name vlc"'
            subprocess.run(command, shell=True)
        
            
        else:
            update_status(f"I could not find any open software named {software_name}")
            speak(f"i could not find any open software named {software_name}")
    except Exception as e:
        update_status(f"Error: {e}")
def wikipedia_search(query):
    try:
        speak(f"searching wikipedia for {query}...")
        result=wikipedia.summary(query,sentences=2)
        update_status(f"wikipedia result:{result}")
        speak(result)
    except wikipedia.exceptions.PageError:
        update_status('no results found in wikipedia')
        speak('no result found in wikipedia')
def tell_joke():
    joke=pyjokes.get_joke()
    update_status(f"joke:{joke}")
    speak(joke)
    speak("hahahhahahhaaahahaaaaaaa...") 

def listen_for_wake_word():
    with sr.Microphone() as source:
        update_status("Listening for wake up word....")
        while True:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            recorded_audio=recognizer.listen(source)
            try:
                text=recognizer.recognize_google(recorded_audio,language='en_us')
                text=text.lower()
                if 'alexa' in text:
                    update_status('wake up word detected!')
                    greet_user()
                    update_status('HII SIR ,HOW CAN HELP YOU')
                    speak('Hii sir ,how can I help you')
                    
                    return True
            except Exception as ex:
                update_status(' I could not understand audio,please try again')
                speak("I could not understant audio, please try again")
def cmd():
    with sr.Microphone() as source:
        update_status("clearing background noise...please wait!...")
        recognizer.adjust_for_ambient_noise(source,duration=0.5)
        update_status("Ask me anything")
        recorded_audio=recognizer.listen(source)
    try:
        text=recognizer.recognize_google(recorded_audio,language='en_us')
        text=text.lower()
        update_status('your message:',text)
    
    
        if 'stop' in text:
            update_status('stopping the program .... goodbyeee....!')
            speak('stopping the program ...goodbyeee...!')
            sys.exit()
        if 'open' in text:
            software_name=text.replace('open','').strip()
            open_software(software_name)
        elif 'close' in text:
            software_name=text.replace('close','').strip()
            close_software(software_name)
        elif 'time' in text:
            current_time=datetime.datetime.now().strftime('%H:%M:%S')
            update_status(f"The time is {current_time}.")
            speak(current_time)
        elif 'what is your name' in text:
            update_status('My name is JARVIS your Artificial intelligence')
            speak('My name is jarvis Your artificial intelligence')
        elif 'wikipedia' in text:
            search_query=text.replace('wikipedia','').strip()
            wikipedia_search(search_query)
        elif 'joke' in text:
            tell_joke()
    except Exception as ex:
        update_status(f"Error: {ex}")

        
def main():
    if listen_for_wake_word():
        while True:
            cmd()  
thread = threading.Thread(target=main)
thread.start()

root.mainloop()           
    

                
                               

        
            
            
            
