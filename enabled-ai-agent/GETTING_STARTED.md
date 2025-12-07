# Enabled Voice AI Agent - Complete Integration Guide

## 📋 Project Overview

Your **Enabled Voice AI Agent** is a fully integrated Python application that combines:
- 🤖 **AI Agent** (Google Gemini)
- 🎙️ **Speech-to-Text** (Google Speech Recognition)
- 🔊 **Text-to-Speech** (pyttsx3)
- 💾 **Persistent Storage** (SQLite)

---

## 🎯 What's Been Integrated

### Core Modules
1. **main.py** - Application entry point with 3 modes
2. **agent.py** - AI processing with Gemini API
3. **stt.py** - Audio to text conversion
4. **tts.py** - Text to audio conversion
5. **audio_io.py** - Audio recording/playback
6. **db.py** - Conversation database
7. **config.py** - Centralized configuration

### Supporting Files
- **requirements.txt** - All Python dependencies
- **.env.example** - Environment setup template
- **setup.bat** - Windows automatic setup
- **setup.sh** - Linux/macOS automatic setup
- **README.md** - Complete documentation
- **INTEGRATION.md** - Integration details

---

## 🚀 Getting Started (Windows)

### Option 1: Automatic Setup (Recommended)
```powershell
# Double-click setup.bat or run:
.\setup.bat
```

### Option 2: Manual Setup
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Edit .env and add your GEMINI_API_KEY
notepad .env
```

---

## 🚀 Getting Started (Linux/macOS)

### Option 1: Automatic Setup (Recommended)
```bash
# Run setup script
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your GEMINI_API_KEY
nano .env  # or vi .env
```

---

## 📖 How to Use

### 1. Text Mode (Interactive Chat)
```bash
python main.py
```
**Features:**
- Chat with AI in terminal
- Type `history` to see past conversations
- Type `exit` to quit
- Automatic conversation saving

**Example:**
```
🤖 AI Agent - Text Mode
Type 'exit' to quit, 'history' to see previous conversations

You: What is machine learning?
AI: Machine learning is a subset of artificial intelligence...

You: history
📜 Conversation History:
ID: 1 | 2024-12-06 10:30:45
  You: What is Python?
  AI: Python is a high-level programming language...
```

### 2. Voice Mode (Audio Input/Output)
```bash
python main.py --mode voice
```
**Features:**
- Record audio directly or load audio files
- Automatic transcription
- AI response via voice
- Save audio responses

**Workflow:**
1. Record audio or load file
2. Audio is transcribed to text
3. AI processes the text
4. Response is converted to audio
5. Audio plays automatically

### 3. File Processing Mode
```bash
python main.py --file audio.wav --output response.txt
```
**Features:**
- Process single audio file
- Save AI response to text file
- Perfect for batch operations

---

## ⚙️ Configuration

### API Setup
1. Get GEMINI_API_KEY from: https://makersuite.google.com/app/apikey
2. Add to `.env` file:
```env
GEMINI_API_KEY=your_key_here
```

### Customize Settings (config.py)

**Audio Settings:**
```python
SAMPLE_RATE = 16000        # Hz
CHANNELS = 1               # Mono
RECORDING_DURATION = 5     # Seconds
```

**Voice Settings:**
```python
TTS_LANGUAGE = "english"   # english, hindi
TTS_ACCENT = "us"          # us, uk, indian, australian
TTS_GENDER = "male"        # male, female
TTS_SPEED = 1.0            # 0.5-2.0
TTS_VOLUME = 1.0           # 0.0-1.0
```

**STT Settings:**
```python
STT_LANGUAGE = "en-US"     # Language code
```

---

## 📊 Database

### Auto Features
- All conversations automatically saved
- Includes user input, AI response, timestamp
- Optional: Audio file paths
- Configurable retention (default: 30 days)

### Access History
```python
from db import get_conversation_history, clear_old_conversations

# View recent conversations
history = get_conversation_history(limit=10)
for item in history:
    print(f"User: {item[1]}")
    print(f"AI: {item[2]}")
    print(f"Time: {item[3]}\n")

# Clean old data
clear_old_conversations(days=30)
```

---

## 🔌 Module Integration

### Agent Module
```python
from agent import ask_agent, ask_agent_with_context

# Simple query
response = ask_agent("What is AI?")

# With context
response = ask_agent_with_context(
    prompt="Explain this concept",
    context="We are discussing machine learning"
)
```

### STT Module
```python
from stt import speech_to_text

# Convert audio to text
text = speech_to_text(
    input_path="audio.wav",
    output_path="transcription.txt",
    language="en-US"
)
```

### TTS Module
```python
from tts import text_to_speech

# Convert text to speech
text_to_speech(
    text="Hello world",
    language="english",
    accent="us",
    gender="male",
    output_path="response.wav"
)
```

### Audio I/O Module
```python
from audio_io import record_audio, save_audio, play_audio
import numpy as np

# Record audio
audio = record_audio(duration=5)

# Save to file
save_audio("recording.wav", audio)

# Play audio
play_audio("recording.wav")
```

### Database Module
```python
from db import init_db, save_conversation, get_conversation_history

# Initialize database
init_db()

# Save conversation
save_conversation(
    user_input="Hello",
    agent_response="Hi there!",
    audio_input="rec.wav",
    audio_output="resp.wav"
)

# Retrieve history
history = get_conversation_history(limit=5)
```

---

## 🛠️ Troubleshooting

### Issue: "API key missing"
**Solution:** 
1. Ensure `.env` file exists
2. Add valid GEMINI_API_KEY
3. File should be in project root

### Issue: Audio recording fails
**Solution:**
- Check microphone connection
- Verify sounddevice is installed: `pip install sounddevice`
- Install system audio libraries:
  - Ubuntu/Debian: `sudo apt-get install python3-dev portaudio19-dev`
  - macOS: `brew install portaudio`
  - Windows: Usually automatic

### Issue: Speech recognition not working
**Solution:**
- Check internet connection (Google API requires it)
- Verify language code is valid
- Try with clear audio input

### Issue: Text-to-speech has no sound
**Solution:**
- Check system volume
- Verify pyttsx3 is working: `python -c "import pyttsx3; pyttsx3.init().say('test'); pyttsx3.init().runAndWait()"`
- Check audio output device

---

## 📁 Project Structure Explained

```
enable-ai-agent/
│
├── main.py                 # Entry point - choose between text/voice/file mode
├── agent.py                # AI brain - communicates with Gemini API
├── stt.py                  # Ears - converts speech to text
├── tts.py                  # Mouth - converts text to speech
├── audio_io.py             # Audio hardware - record/play
├── db.py                   # Memory - stores conversations
├── config.py               # Settings - configures everything
│
├── requirements.txt        # Python packages needed
├── .env.example           # Template for API keys
│
├── setup.bat              # Windows automatic setup
├── setup.sh               # Linux/Mac automatic setup
│
├── README.md              # User guide
├── INTEGRATION.md         # Integration details (this file)
│
└── agent_conversations.db # Database (created on first run)
```

---

## 🔄 Data Flow Diagrams

### Text Mode
```
User Input
    ↓
[main.py - text_mode()]
    ↓
[agent.py - ask_agent()]
    ↓
Google Gemini API
    ↓
AI Response
    ↓
[db.py - save_conversation()]
    ↓
Database
    ↓
Display to User
```

### Voice Mode (Full Pipeline)
```
Audio Input (microphone or file)
    ↓
[audio_io.py - record_audio() / load file]
    ↓
[stt.py - speech_to_text()]
    ↓
Google Speech Recognition API
    ↓
Transcribed Text
    ↓
[agent.py - ask_agent()]
    ↓
Google Gemini API
    ↓
AI Response Text
    ↓
[tts.py - text_to_speech()]
    ↓
pyttsx3 / System Voices
    ↓
[audio_io.py - play_audio()]
    ↓
Speaker Output
    ↓
[db.py - save_conversation()]
    ↓
Database
```

---

## 🎓 Learning Path

### Beginner
1. Start with text mode: `python main.py`
2. Test various prompts
3. Check conversation history
4. Read README.md

### Intermediate
1. Try voice mode: `python main.py --mode voice`
2. Explore config.py settings
3. Customize TTS voice parameters
4. Process audio files

### Advanced
1. Use modules programmatically
2. Build custom applications
3. Integrate with other APIs
4. Extend functionality

---

## 📈 Performance Tips

1. **Reduce API Calls:** Cache common responses
2. **Optimize Audio:** Use lower sample rates for faster processing
3. **Database:** Periodically clean old conversations
4. **Memory:** Use file mode for large batches instead of voice mode

---

## 🔐 Security Notes

1. Never commit `.env` file to git (already in .gitignore)
2. Use separate API keys for development and production
3. Limit database retention for privacy
4. Be careful with audio file storage

---

## 🚢 Deployment

### Local Development
```bash
python main.py
```

### Production (with logging)
```bash
python main.py > logs/app.log 2>&1 &
```

### Docker (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

---

## 📚 Additional Resources

- [Google Gemini API Docs](https://ai.google.dev/)
- [SpeechRecognition Library](https://github.com/Uberi/speech_recognition)
- [pyttsx3 Documentation](https://pyttsx3.readthedocs.io/)
- [SQLite Tutorial](https://www.sqlite.org/lang.html)

---

## ✨ What's Next?

Potential enhancements:
- [ ] Web interface with Flask/Django
- [ ] Mobile app integration
- [ ] Custom AI model training
- [ ] Multi-language conversation
- [ ] Voice cloning
- [ ] Real-time transcription
- [ ] Cloud deployment
- [ ] Analytics dashboard

---

## 📞 Support

For issues:
1. Check troubleshooting section
2. Review error messages carefully
3. Check logs for details
4. Verify all dependencies installed
5. Ensure API key is valid

---

## 🎉 You're All Set!

Your AI Voice Agent is ready to use. Start with:

```bash
python main.py
```

Enjoy! 🚀
