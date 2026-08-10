
import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import openai
import datetime
from config import api_key
from openai import OpenAI

client = OpenAI(api_key=api_key)
engine = pyttsx3.init()
openai.api_key = api_key

conversation = []

def say(text):
    engine.say(text)
    engine.runAndWait()

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language='en-IN')
            print(query)
            return query.lower()
        except Exception as e:
            print("Some error occurred, Sorry")
            return "none"

def ai(query):
    conversation.append({"role": "user", "content": query})
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=conversation
    )

    output_text = response.choices[0].message.content.strip()
    conversation.append({"role": "assistant", "content": output_text})
    print(output_text)
    say(output_text)

def confirm_action(action_text):

    engine.say(f"I heard: {action_text}. Should I do that?")
    print(f"I heard: {action_text}. Should I do that?")
    response = takecommand()
    if any(word in response for word in ["yes", "yeah", "yup", "sure", "please"]):
        return True
    else:
        say("Okay, what else would you like me to do?")
        return False

if __name__ == "__main__":
    print("pycharm")
    say("Hello, I am your assistant")
    while True:
        print("Listening...")
        query = takecommand()
        if query == "none":
            continue


        sites = [
            ["youtube", "https://www.youtube.com"],
            ["google", "https://www.google.com"],
            ["instagram", "https://www.instagram.com"]
        ]
        for site in sites:
            if f"open {site[0]}" in query:
                if confirm_action(f"open {site[0]}"):
                    say(f"Opening {site[0]}")
                    webbrowser.open_new_tab(site[1])


        apps = [
            ["edge", r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Edge.lnk"],
            ["power point", r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\PowerPoint.lnk"],
            ["v s code", r"C:\Users\tanis\OneDrive\Desktop\Visual Studio Code.lnk"]
        ]
        for app in apps:
            if f"open {app[0]}" in query:
                if confirm_action(f"open {app[0]}"):
                    say(f"Opening {app[0]}")
                    os.startfile(app[1])


        if "play music" in query:
            if confirm_action("play music"):
                say("Opening music")
                musicPath = r"C:\Users\tanis\Downloads\Rihanna - Diamonds.mp3"
                os.startfile(musicPath)


        elif "the time" in query:
            strfTime = datetime.datetime.now().strftime("%H:%M")
            say(f"The time is {strfTime}")


        elif "using artificial intelligence" in query:
            if confirm_action(query):
                try:
                    ai(query)
                except Exception as e:
                    say("Sorry, I ran into an error")
                    print(e)











