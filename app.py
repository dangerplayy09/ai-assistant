# ------------------ IMPORTS ------------------
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import streamlit as st
import urllib.parse

# ------------------ CONFIG ------------------
st.set_page_config(page_title="AI Voice Assistant", layout="centered")

engine = pyttsx3.init()

# ------------------ FUNCTIONS ------------------
def talk(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            st.info(" Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            return command.lower()
    except:
        return ""

def run_assistant(command):

    if "play" in command:
        song = command.replace("play", "").strip()
        query = urllib.parse.quote(song)
        url = f"https://www.youtube.com/results?search_query={query}"
        talk(f"Playing {song} on YouTube")
        return f"YouTube Search: {url}"

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        talk(f"The time is {time}")
        return f" Current Time: {time}"

    elif "search" in command:
        try:
            query = command.replace("search", "")
            info = wikipedia.summary(query, 2)
            talk(info)
            return info
        except:
            return " No Wikipedia result found."

    elif "open youtube" in command:
        talk("Opening YouTube")
        return "https://www.youtube.com"

    elif "who are you" in command:
        reply = "I am a Python virtual assistant."
        talk(reply)
        return reply

    else:
        talk("Sorry, I don't understand.")
        return "Command not recognized."

# ------------------ UI ------------------
st.title(" Python AI Assistant")
st.write("Talk or type to chat with your assistant")

# Chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# Text input
user_text = st.text_input(" Type your message")

col1, col2 = st.columns(2)

with col1:
    if st.button(" Speak"):
        command = take_command()
        if command:
            response = run_assistant(command)
            st.session_state.chat.append(("You", command))
            st.session_state.chat.append(("Assistant", response))

with col2:
    if st.button(" Send"):
        if user_text:
            response = run_assistant(user_text)
            st.session_state.chat.append(("You", user_text))
            st.session_state.chat.append(("Assistant", response))

# Chat display
st.divider()
for sender, msg in st.session_state.chat:
    if sender == "You":
        st.markdown(f"** You:** {msg}")
    else:
        st.markdown(f"** Assistant:** {msg}")