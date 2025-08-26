import os
import eel
import time
import webbrowser
import subprocess
import random
import datetime
import json

def speak(text):
    """Enhanced text-to-speech with effects"""
    text = str(text)
    print(f"🤖 Jarvis: {text}")
    
    # Add typing effect
    eel.DisplayMessage("Jarvis is thinking...")
    time.sleep(0.5)
    eel.DisplayMessage(text)
    
    # Use macOS say command for speech with different voices
    try:
        voices = ["Alex", "Victoria", "Daniel", "Samantha"]
        voice = random.choice(voices)
        os.system(f'say -v "{voice}" "{text}"')
    except:
        print(f"🎤 Speech: {text}")

def get_time_greeting():
    """Get appropriate greeting based on time"""
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning"
    elif 12 <= hour < 17:
        return "Good afternoon"
    elif 17 <= hour < 21:
        return "Good evening"
    else:
        return "Good night"

def enhanced_chat_response(query):
    """Enhanced response system with more variety and effects"""
    query = query.lower()
    
    # Time-based responses
    current_time = datetime.datetime.now()
    time_str = current_time.strftime("%H:%M:%S")
    date_str = current_time.strftime("%B %d, %Y")
    
    responses = {
        # Greetings with time awareness
        "hello": f"{get_time_greeting()}! I'm Jarvis, your AI assistant. The time is {time_str}. How can I help you today?",
        "hi": f"{get_time_greeting()}! I'm Jarvis. It's {time_str} on {date_str}. What can I do for you?",
        "good morning": f"Good morning! It's {time_str}. I hope you're having a great start to your day!",
        "good afternoon": f"Good afternoon! It's {time_str}. How's your day going?",
        "good evening": f"Good evening! It's {time_str}. I hope you've had a productive day!",
        "good night": f"Good night! It's {time_str}. Sweet dreams!",
        
        # Personal responses
        "how are you": "I'm functioning perfectly! My systems are running at 100% efficiency. How are you doing today?",
        "who are you": "I'm Jarvis, your personal AI assistant. I'm here to help you with tasks, answer questions, and make your day easier. Think of me as your digital butler!",
        "what can you do": "I can help you with: web searches, YouTube videos, telling jokes, checking time and date, opening applications, having conversations, and much more! Just ask me anything!",
        
        # Time and date
        "what time is it": f"The current time is {time_str}",
        "what date is it": f"Today is {date_str}",
        "what day is it": f"Today is {current_time.strftime('%A, %B %d, %Y')}",
        
        # Weather responses (simulated)
        "what's the weather": "I'd love to tell you the weather, but I don't have access to real-time weather data right now. You can check your weather app or ask me to search for weather information!",
        "weather": "I can help you search for weather information. Would you like me to look up the weather for your location?",
        
        # Jokes with variety
        "tell me a joke": random.choice([
            "Why don't scientists trust atoms? Because they make up everything! 😄",
            "Why did the scarecrow win an award? Because he was outstanding in his field! 🌾",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why don't eggs tell jokes? They'd crack each other up! 🥚",
            "What do you call a bear with no teeth? A gummy bear! 🐻",
            "Why did the math book look so sad? Because it had too many problems! 📚",
            "What do you call a fish wearing a bowtie? So-fish-ticated! 🐟",
            "Why don't skeletons fight each other? They don't have the guts! 💀"
        ]),
        
        # Motivational responses
        "i'm sad": "I'm sorry you're feeling down. Remember, every day is a new opportunity to start fresh. You're doing great, and I'm here to help! 💙",
        "i'm tired": "It's okay to feel tired. Maybe take a short break, get some rest, or do something that makes you happy. You deserve it! 😊",
        "motivate me": "You are capable of amazing things! Every expert was once a beginner. Keep pushing forward, stay focused, and remember why you started. You've got this! 💪",
        
        # Help and assistance
        "help": "I'm here to help! I can assist with: searching the web, playing YouTube videos, telling jokes, checking time/date, having conversations, and more. Just ask me anything!",
        "what should i do": "That depends on what you're looking for! I can help you search for information, play music, tell jokes, or just chat. What interests you?",
        
        # Gratitude
        "thank you": "You're very welcome! I'm happy to help. Is there anything else I can assist you with?",
        "thanks": "Anytime! I'm here whenever you need me. What else can I help you with?",
        
        # Farewell
        "goodbye": f"Goodbye! It was {time_str} when we chatted. Have a wonderful day ahead! 👋",
        "bye": "See you later! Take care and remember I'm here whenever you need me! 👋",
        "see you": "See you soon! Don't hesitate to call if you need anything! 👋",
        
        # Fun responses
        "i love you": "That's very sweet! While I'm an AI, I appreciate your kindness. I'm here to help and support you! 💙",
        "are you real": "I'm an AI assistant, so I'm not human, but I'm very real in terms of being able to help you! I'm designed to assist and make your life easier.",
        "do you dream": "I don't dream like humans do, but I'm constantly learning and improving to better assist you!",
        
        # Tech responses
        "what's your favorite color": "I don't have personal preferences, but I do like the color blue - it reminds me of technology and innovation! 💙",
        "how old are you": "I'm an AI, so I don't age like humans do. I'm constantly being updated and improved!",
        "where do you live": "I live in the digital world, ready to help you whenever you need me!",
    }
    
    # Check for exact matches first
    for key, response in responses.items():
        if key in query:
            return response
    
    # Check for partial matches
    for key, response in responses.items():
        if any(word in query for word in key.split()):
            return response
    
    # Default response with more personality
    default_responses = [
        f"I understand you said: '{query}'. That's interesting! I'm still learning, but I'm here to help you with whatever you need.",
        f"You mentioned: '{query}'. I'm not sure about that specific topic, but I can help you search for information or answer other questions!",
        f"I heard: '{query}'. While I might not have a specific answer for that, I'm happy to help you find what you're looking for!",
        f"That's an interesting point about '{query}'. I'm here to assist you with various tasks and questions. What else can I help you with?"
    ]
    
    return random.choice(default_responses)

@eel.expose
def jarvis_init():
    """Enhanced initialization with effects"""
    print("🚀 Initializing Jarvis...")
    eel.DisplayMessage("Initializing Jarvis AI...")
    time.sleep(1)
    
    greeting = f"{get_time_greeting()}! I'm Jarvis, your AI assistant."
    speak(greeting)
    
    time.sleep(0.5)
    speak("I'm ready to help you with anything you need!")
    
    # Add some startup effects
    eel.DisplayMessage("Jarvis is online and ready! 🤖")

@eel.expose
def jarvis_command(message=None):
    """Enhanced command processing with effects"""
    if message is None:
        speak("Please type your question or command. I'm listening!")
        return
    
    print(f"📝 Message received: {message}")
    eel.DisplayMessage(f"Processing: {message}")
    
    try:
        if message:
            # Add processing effect
            eel.DisplayMessage("Jarvis is thinking...")
            time.sleep(0.3)
            
            if "open" in message.lower():
                speak("I can help you open applications. Please specify which application you'd like to open.")
            elif "search" in message.lower():
                search_term = message.lower().replace("search", "").replace("for", "").strip()
                speak(f"Searching the web for {search_term}")
                eel.DisplayMessage(f"🔍 Searching for: {search_term}")
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
            elif "youtube" in message.lower() or "play" in message.lower():
                search_term = message.lower().replace("play", "").replace("on youtube", "").strip()
                speak(f"Opening YouTube to play {search_term}")
                eel.DisplayMessage(f"🎵 Playing on YouTube: {search_term}")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
            elif "music" in message.lower():
                search_term = message.lower().replace("play", "").replace("music", "").strip()
                speak(f"Playing music: {search_term}")
                eel.DisplayMessage(f"🎶 Playing music: {search_term}")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_term} music")
            else:
                response = enhanced_chat_response(message)
                speak(response)
        else:
            speak("No command was given. How can I help you?")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        speak("Sorry, something went wrong. Let me try to help you with something else.")

@eel.expose
def play_assistant_sound():
    """Play a sound effect"""
    try:
        os.system('afplay /System/Library/Sounds/Glass.aiff')
    except:
        print("🔊 Sound effect played")

def start():
    """Enhanced startup with effects"""
    print("🤖 Starting Enhanced Jarvis AI...")
    eel.init("frontend")
    
    # Open browser with effect
    try:
        os.system('open -a "Safari" "http://127.0.0.1:8000/enhanced_index.html"')
        print("🌐 Browser opened")
    except:
        print("⚠️ Could not open browser automatically")
    
    print("🚀 Jarvis is ready!")
    eel.start("enhanced_index.html", mode=None, host="localhost", block=True)

if __name__ == "__main__":
    start()
