# MJ AI Assistant - Voice Controlled Personal AI

A Python-based Voice-Controlled AI System that listens to your commands and performs actions using Google Gemini API.

## Features

✅ **Voice Recognition** - Understands your voice commands  
✅ **AI Responses** - Powered by Google Gemini API  
✅ **Web Automation** - Opens YouTube, WhatsApp, Google  
✅ **Weather Information** - Gets current weather  
✅ **Camera Integration** - Takes and analyzes photos  
✅ **Text-to-Speech** - Speaks out loud responses  

## Quick Start

### 1. Install Python 3.12+
```bash
python --version
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Gemini API Key
- Go to: https://aistudio.google.com
- Click "Get API Key"
- Copy your API key

### 4. Add API Key to Code
Open `mj.py` and replace:
```python
genai.configure(api_key="PASTE_YOUR_API_KEY_HERE")
```

### 5. Run the Assistant
```bash
python mj.py
```

### 6. Use Voice Commands
Say "Hey MJ" followed by your command:
- "Hey MJ, open YouTube"
- "Hey MJ, what's the weather?"
- "Hey MJ, take a photo"
- "Hey MJ, what is AI?"

## System Requirements

- Windows 10 or higher
- 4GB RAM minimum
- Microphone (built-in or external)
- Internet connection
- Python 3.12+

## Project Structure

```
MJ_AI/
├── mj.py                  # Main assistant code
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Technologies Used

- **Speech Recognition**: Google Speech API
- **AI Model**: Google Gemini Pro
- **Text-to-Speech**: pyttsx3
- **Computer Vision**: OpenCV
- **Web Automation**: Webbrowser, PyAutoGUI

## Troubleshooting

**Microphone not working?**
- Check Windows Settings → Privacy → Microphone

**API Key Error?**
- Verify API key is pasted correctly without extra spaces

**No internet?**
- Check WiFi/Ethernet connection

**Camera issues?**
- Enable camera in Device Manager
- Or use mobile webcam (DroidCam/Iriun)

## Future Upgrades

- WhatsApp message automation
- Face recognition
- Instagram automation
- Custom wake words
- GUI interface
- Task scheduling

## License

Open source - Feel free to modify and use

---

Happy Voice Command! 🎤🚀
