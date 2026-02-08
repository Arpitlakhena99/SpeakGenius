import speech_recognition as sr
import pyttsx3
import webbrowser
import google.generativeai as genai
import pyautogui
import requests
import cv2
import time

# ====== PASTE YOUR GEMINI API KEY HERE ======
genai.configure(api_key="AIzaSyBpcrFrYlK1JpWYRcM5vx4zAGhqxv9TB-k")

model = genai.GenerativeModel("gemini-pro")

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    """Convert text to speech"""
    print("MJ:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to user voice and convert to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        try:
            audio = r.listen(source, timeout=5)
            return r.recognize_google(audio).lower()
        except sr.UnknownValueError:
            print("Could not understand audio")
            return ""
        except sr.RequestError:
            print("Internet error. Check your connection.")
            return ""
        except Exception as e:
            print(f"Error: {e}")
            return ""

def ask_gemini(prompt):
    """Get response from Gemini AI"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return "Sorry, I couldn't process that request."

def open_website(url, name):
    """Open website in browser"""
    speak(f"Opening {name}")
    webbrowser.open(url)
# weather functionality using wttr.in API, which is free and does not require an API key. It provides current weather information based on the user's location.
def get_weather():
    """Get weather information"""
    try:
        # Using wttr.in API (free, no API key needed)
        response = requests.get('https://wttr.in/?format=3')
        weather_info = response.text
        speak(f"Current weather: {weather_info}")
    except:
        speak("Could not fetch weather. Please check your internet connection.")
# Camera functionality using OpenCV , to pass the captured image to Gemini Vision for analysis.
def take_photo_with_camera():
    """Take photo using webcam"""
    try:
        speak("Opening camera...")
        cap = cv2.VideoCapture(0)
        speak("Photo will be taken in 3 seconds...")
        time.sleep(3)
        
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("captured_photo.jpg", frame)
            speak("Photo captured successfully")
            cap.release()
            cv2.destroyAllWindows()
            return "captured_photo.jpg"
        else:
            speak("Could not capture photo")
            cap.release()
            return None
    except Exception as e:
        speak(f"Camera error: {str(e)}")
        return None

def analyze_image(image_path):
    """Analyze image using Gemini Vision"""
    try:
        speak("Analyzing image...")
        # Using Gemini's vision capabilities
        image_file = genai.upload_file(image_path)
        vision_model = genai.GenerativeModel("gemini-pro-vision")
        
        response = vision_model.generate_content([
            "Please analyze this image and describe what you see in detail.",
            image_file
        ])
        
        analysis = response.text
        speak(f"Image analysis: {analysis}")
        return analysis
    except Exception as e:
        speak(f"Could not analyze image: {str(e)}")
        return None

def main():
    """Main function to run MJ AI Assistant"""
    speak("MJ AI Assistant is online. Say 'Hey MJ' to start.")
    
    while True:
        try:
            command = listen()
            
            if not command:
                continue
            
            print(f"You said: {command}")
            
            if "hey mj" in command or "mj" in command:
                speak("Yes, what can I do?")
                task = listen()
                
                if not task:
                    continue
                
                print(f"Task: {task}")
                
                # YouTube
                if "youtube" in task:
                    open_website("https://youtube.com", "YouTube")
                
                # WhatsApp
                elif "whatsapp" in task:
                    open_website("https://web.whatsapp.com", "WhatsApp")
                
                # Google
                elif "google" in task or "search" in task:
                    search_query = task.replace("search", "").replace("google", "").strip()
                    url = f"https://google.com/search?q={search_query}"
                    speak(f"Searching for {search_query}")
                    webbrowser.open(url)
                
                # Weather
                elif "weather" in task:
                    get_weather()
                
                # Camera
                elif "photo" in task or "camera" in task:
                    photo_path = take_photo_with_camera()
                    if photo_path:
                        analyze = input("Do you want me to analyze the image? (yes/no): ")
                        if analyze.lower() in ["yes", "y"]:
                            analyze_image(photo_path)
                
                # For other tasks, use Gemini AI
                else:
                    reply = ask_gemini(task)
                    speak(reply)
                 # Return to listening mode after handling voice command
                    speak("Is there anything else you need?")   
        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            speak("An error occurred. Please try again.")

if __name__ == "__main__":
    main()
