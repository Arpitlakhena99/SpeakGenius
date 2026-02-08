"""
Test Microphone Input
This script tests if your microphone is working and can capture voice commands
"""

import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    """Convert text to speech"""
    print(f"🔊 MJ: {text}")
    engine.say(text)
    engine.runAndWait()

def test_microphone():
    """Test microphone functionality"""
    print("\n" + "="*60)
    print("🎤 MICROPHONE TEST")
    print("="*60)
    
    speak("Testing microphone. Say something!")
    print("\n⏳ Listening for 5 seconds... (Say something!)")
    
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("🎤 Microphone is ready...")
            audio = r.listen(source, timeout=5)
            print("✅ Audio captured!")
            
            print("\n⏳ Recognizing speech...")
            text = r.recognize_google(audio).lower()
            
            print(f"\n✅ SUCCESS!")
            print(f"You said: '{text}'")
            speak(f"I heard you say: {text}")
            
    except sr.UnknownValueError:
        print("\n❌ Could not understand the audio")
        speak("Sorry, I could not understand what you said")
    except sr.RequestError as e:
        print(f"\n❌ Internet/API Error: {e}")
        speak("Sorry, there was an internet connection error")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("⚠️ Make sure PyAudio is installed or try the TEXT TEST instead")
        speak("There was an error with the microphone")

if __name__ == "__main__":
    test_microphone()
    print("\n" + "="*60)
    print("Microphone test complete!")
    print("="*60 + "\n")
