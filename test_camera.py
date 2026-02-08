"""
Test Camera/Webcam
This script tests if your camera is working and can capture photos
"""

import cv2
import pyttsx3
import time
import os

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    """Convert text to speech"""
    print(f"🔊 MJ: {text}")
    engine.say(text)
    engine.runAndWait()

def test_camera():
    """Test camera functionality"""
    print("\n" + "="*60)
    print("📷 CAMERA TEST")
    print("="*60)
    
    try:
        speak("Testing camera. Initializing webcam...")
        print("⏳ Initializing camera...")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Camera not found or cannot be accessed")
            speak("Could not access the camera")
            return False
        
        print("✅ Camera initialized!")
        speak("Camera found. Photo will be taken in 3 seconds")
        
        print("⏳ Waiting 3 seconds before capture...")
        time.sleep(3)
        
        ret, frame = cap.read()
        
        if ret:
            # Save the photo
            photo_path = "test_photo.jpg"
            cv2.imwrite(photo_path, frame)
            
            print(f"✅ SUCCESS!")
            print(f"📸 Photo captured and saved as: {photo_path}")
            speak("Photo captured successfully")
            
            # Show photo info
            height, width = frame.shape[:2]
            print(f"📊 Photo Details:")
            print(f"   - Size: {width}x{height} pixels")
            print(f"   - Location: {os.path.abspath(photo_path)}")
            
            speak(f"Photo saved as {photo_path}")
            
            cap.release()
            cv2.destroyAllWindows()
            return True
        else:
            print("❌ Could not capture frame from camera")
            speak("Could not capture image from camera")
            cap.release()
            return False
            
    except Exception as e:
        print(f"❌ Camera Error: {e}")
        speak(f"Camera error: {str(e)}")
        return False

def list_cameras():
    """List available cameras"""
    print("\n📷 Checking available cameras...")
    available_cameras = 0
    
    for i in range(5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"   ✅ Camera {i} is available")
            available_cameras += 1
            cap.release()
        else:
            print(f"   ❌ Camera {i} is not available")
    
    if available_cameras == 0:
        print("\n⚠️  No cameras found!")
        print("   Please check if your camera is connected and enabled")
    
    return available_cameras > 0

if __name__ == "__main__":
    has_camera = list_cameras()
    
    if has_camera:
        print("\n" + "-"*60)
        test_camera()
    
    print("\n" + "="*60)
    print("Camera test complete!")
    print("="*60 + "\n")
