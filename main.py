import os
import time
import pyttsx3
import speech_recognition as sr
from googletrans import Translator
import pyautogui
import requests
import webbrowser
import pywhatkit
from twilio.rest import Client
import wikipedia
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import datetime
import subprocess
import tkinter as tk


# TTS
engine = pyttsx3.init()
engine.setProperty('rate', 170)

# Translator
translator = Translator()
LANGUAGES = {
    'english': 'en'
}
user_language = 'english'


# DeepSeek
DEEPSEEK_API_KEY = "sk-..."  # replace with your key
def deepseek_query(prompt):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    json_data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are Jarvis, a multilingual assistant."},
            {"role": "user", "content": prompt}
        ]
    }
    try:
        response = requests.post("https://api.deepseek.com/v1/chat/completions", headers=headers, json=json_data, timeout=10)
        return response.json()['choices'][0]['message']['content']
    except:
        return "I am  not able to listen properly."

# Twilio
TWILIO_SID = 'ACa44feeea8632e0d8ddc5f91744238360'
TWILIO_AUTH_TOKEN = '9191ff9fb87a8b57d016ad95176833e5'
TWILIO_PHONE_NUMBER = '+15679993886'

# Contacts
contacts = {
    "Ammi": "+918861503010",
    "Abbu": "+918088537345",
    "Arshad bhaiya": "+919019043007"
}

# Spotipy
SPOTIPY_CLIENT_ID = "998b36b2613d4f0597a3013437f6cab5"
SPOTIPY_CLIENT_SECRET = "690c06d53a094d0cae26cf373e60e8a2"
SPOTIPY_REDIRECT_URI = "https://open.spotify.com/"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope="user-read-playback-state,user-modify-playback-state,user-read-currently-playing"
))

# speak
def speak(text):
    try:
        translated = translator.translate(text, dest=LANGUAGES.get(user_language, 'en')).text
    except:
        translated = text
    engine.say(translated)
    engine.runAndWait()

# listen
def listen(timeout=5):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source, phrase_time_limit=timeout)
    try:
        return r.recognize_google(audio)
    except:
        return ""

# PC control
def control_pc(command):
    command = command.lower()
    if "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")
    elif "shutdown" in command:
        os.system("shutdown /s /t 1")
        speak("Shutting down")
    elif "restart" in command:
        os.system("shutdown /r /t 1")
        speak("Restarting")
    elif "screenshot" in command:
        pyautogui.screenshot("screenshot.png")
        speak("Screenshot taken")
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
    elif "play on youtube" in command:
        speak("What should I play on YouTube?")
        yt_query = listen()
        pywhatkit.playonyt(yt_query)
        speak(f"Playing {yt_query} on YouTube")
    elif "spotify" in command:
        speak("What would you like to play on Spotify?")
        song = listen()
        results = sp.search(q=song, limit=1, type="track")
        if results['tracks']['items']:
            track_uri = results['tracks']['items'][0]['uri']
            sp.start_playback(uris=[track_uri])
            speak(f"Playing {song} on Spotify")
        else:
            speak("I could not find that song on Spotify.")
    elif "time" in command:
        speak(time.strftime("The time is %H:%M"))
    elif "date" in command:
        speak(time.strftime("Today is %A, %B %d, %Y"))
    elif "open twitter" in command:
        webbrowser.open("https://twitter.com")
        speak("Opening Twitter")
    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening youtube")
    elif "open whatsapp" in command:
        webbrowser.open("https://whatsapp.com")
        speak("Opening whatsapp")
    elif "wikipedia" in command:
        speak("What should I search on Wikipedia?")
        topic = listen()
        try:
            results = wikipedia.summary(topic, sentences=2)
            speak(f"According to Wikipedia, {results}")
            print(f"According to Wikipedia, {results}")
        except wikipedia.exceptions.DisambiguationError:
            speak("That topic is too broad, please be more specific.")
        except wikipedia.exceptions.PageError:
            speak("I could not find anything about that.")
        except:
            speak("Error searching Wikipedia.")

    
    else:
        return False
    return True

root = tk.Tk()
root.title("Jarvis AI Assistant")
root.geometry("400X200")

title_label = tk.Label(root , text="Jarvis AI ASSISTANT", font=("Arial",16))
title_label.pack(pady=10)

status_lable = tk.Label(root , )


# Jarvis loop
def jarvis():
    speak("Hello, I am Jarvis. How can I help you?")
    while True:
        query = listen()
        if "Thank you jarvis" in query or "stop" in query:
            speak("Goodbye!")
            break
        if control_pc(query):
            continue
        response = deepseek_query(query)
        speak(response)

if __name__ == "__main__":
    jarvis()
