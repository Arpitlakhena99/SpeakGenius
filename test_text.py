"""
Test Text Input (No Microphone Required)
This script tests if the AI can respond to text commands
Perfect for testing without a microphone!
"""

import pyttsx3
import google.generativeai as genai

# ====== PASTE YOUR GEMINI API KEY HERE ======
genai.configure(api_key="AIzaSyBpcrFrYlK1JpWYRcM5vx4zAGhqxv9TB-k")

model = genai.GenerativeModel("gemini-pro")

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    """Convert text to speech"""
    print(f"🔊 MJ: {text}")
    engine.say(text)
    engine.runAndWait()

def ask_gemini(prompt):
    """Get response from Gemini AI"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"❌ Gemini API Error: {e}")
        return "Sorry, I couldn't process that request."

def test_text_input():
    """Test AI response with text input"""
    print("\n" + "="*60)
    print("📝 TEXT INPUT TEST (No Microphone Needed)")
    print("="*60)
    
    speak("Text input test started. Type your question when ready!")
    
    test_questions = [
        "What is artificial intelligence?",
        "Tell me a joke",
        "What is 5 plus 5?",
        "Who is Elon Musk?"
    ]
    
    print("\n📋 Quick Test - Pre-loaded questions:")
    print("-" * 60)
    for i, q in enumerate(test_questions, 1):
        print(f"{i}. {q}")
    
    print("\n" + "-"*60)
    print("Enter 1-4 to test a pre-loaded question, or type your own:")
    user_input = input("👤 You: ").strip()
    
    # Check if user entered a number
    if user_input in ['1', '2', '3', '4']:
        question = test_questions[int(user_input)-1]
    else:
        question = user_input if user_input else test_questions[0]
    
    print(f"\n⏳ Processing: '{question}'")
    print("⏳ Waiting for AI response...")
    
    response = ask_gemini(question)
    
    print(f"\n✅ SUCCESS!")
    print(f"Question: {question}")
    print(f"\n📝 Response:")
    print(response)
    
    print("\n🔊 Speaking response...")
    speak(response)

if __name__ == "__main__":
    test_text_input()
    print("\n" + "="*60)
    print("Text input test complete!")
    print("="*60 + "\n")
