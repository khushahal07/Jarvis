import os
import eel
import time
import webbrowser
import subprocess

def speak(text):
    """Simple text-to-speech using system commands"""
    text = str(text)
    print(f"Jarvis: {text}")
    # Use macOS say command for speech
    try:
        os.system(f'say "{text}"')
    except:
        print(f"Speech: {text}")

def simple_chat_response(query):
    """Simple response system without external AI"""
    query = query.lower()
    
    responses = {
        "hello": "Hello! I'm Jarvis, your personal assistant. How can I help you today?",
        "hi": "Hi there! I'm Jarvis. What can I do for you?",
        "how are you": "I'm doing great! Thank you for asking. How are you?",
        "what time is it": f"The current time is {time.strftime('%H:%M:%S')}",
        "what's the weather": "I'm sorry, I don't have access to weather data right now. You can check a weather app or website.",
        "tell me a joke": "Why don't scientists trust atoms? Because they make up everything! 😄",
        "who are you": "I'm Jarvis, your personal AI assistant. I'm here to help you with various tasks.",
        "help": "I can help you with: opening applications, searching the web, playing YouTube videos, telling jokes, and answering questions. Just ask!",
        "goodbye": "Goodbye! Have a great day!",
        "bye": "See you later! Take care!",
        "what can you do": "I can help you search the web, play YouTube videos, tell jokes, answer questions, and have conversations. Just ask me anything!",
        "thank you": "You're welcome! I'm happy to help.",
        "thanks": "You're welcome! Is there anything else I can help you with?"
    }
    
    for key, response in responses.items():
        if key in query:
            return response
    
    return "I understand you said: " + query + ". I'm still learning, but I'm here to help!"

@eel.expose
def jarvis_init():
    print("Initializing Jarvis...")
    speak("Welcome to Jarvis")
    speak("I'm ready to help you!")

@eel.expose
def jarvis_command(message=None):
    if message is None:
        speak("Please type your question or command.")
        return
    
    print(f"Message received: {message}")
    
    try:
        if message:
            if "open" in message.lower():
                speak("I can help you open applications. Please specify which application.")
            elif "search" in message.lower():
                search_term = message.lower().replace("search", "").replace("for", "").strip()
                speak(f"Searching for {search_term}")
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
            elif "youtube" in message.lower() or "play" in message.lower():
                search_term = message.lower().replace("play", "").replace("on youtube", "").strip()
                speak(f"Playing {search_term} on YouTube")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
            else:
                response = simple_chat_response(message)
                speak(response)
        else:
            speak("No command was given.")
    except Exception as e:
        print(f"An error occurred: {e}")
        speak("Sorry, something went wrong.")

def start():
    eel.init("frontend")
    
    # Open browser
    try:
        os.system('open -a "Safari" "http://127.0.0.1:8000/index.html"')
    except:
        pass
    
    eel.start("index.html", mode=None, host="localhost", block=True)

if __name__ == "__main__":
    start()

