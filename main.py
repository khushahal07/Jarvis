import os
import eel
from backend.auth import recoganize
from backend.auth.recoganize import AuthenticateFace
from backend.feature import *
from backend.command import *



def start():
    
    eel.init("frontend") 
    from backend.command import takeAllCommands
    eel.expose(takeAllCommands)
    
    # Play start sound via pygame mixer function in feature
    from backend.feature import play_assistant_sound
    eel.expose(play_assistant_sound)
    play_assistant_sound()
    @eel.expose
    def init():
        eel.hideLoader()
        speak("Welcome to Jarvis")
        speak("Ready for Face Authentication")
        flag = recoganize.AuthenticateFace()
        if flag ==1:
            speak("Face recognized successfully")
            eel.hideFaceAuth()
            eel.hideFaceAuthSuccess()
            speak("Welcome to Your Assistant")
            eel.hideStart()
            play_assistant_sound()
        else:
            speak("Face not recognized. Please try again")
        
    # os.system('start msedge.exe --app="http://127.0.0.1:8000/index.html"')  # Windows command
    os.system('open -a "Safari" "http://127.0.0.1:8000/index.html"')  # macOS command
    
    
    
    eel.start("index.html", mode=None, host="localhost", block=True) 

