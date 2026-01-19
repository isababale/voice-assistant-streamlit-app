# 🔊 Text-to-Speech Communication App

A simple and accessible text-to-speech application built with Streamlit to help individuals who cannot speak communicate more easily. Type your message and have it spoken aloud instantly!

## ✨ Features

- **🎤 Text-to-Speech Conversion**: Type any text and hear it spoken aloud
- **🌍 Multi-language Support**: Supports 12 languages including English, Hausa, Spanish, French, German, Italian, Portuguese, Chinese, Japanese, Korean, Arabic, and Hindi
- **🎚️ Adjustable Speech Speed**: Control speech speed from 0.5x (slow) to 2.0x (fast)
- **⚡ Quick Phrases**: Pre-loaded common phrases for instant communication
- **➕ Custom Phrases**: Add and save your own frequently used phrases
- **🗑️ Clear Button**: Quickly clear the text area to start a new message
- **📱 Mobile Friendly**: Works on phones, tablets, and computers
- **🔄 Auto-play**: Audio plays automatically when you click "Speak"

## 🚀 Live Demo

[Click here to try the app](https://your-app-url.streamlit.app) *(Update this link after deployment)*

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🛠️ Installation

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/text-to-speech-app.git
   cd text-to-speech-app
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Install ffmpeg for advanced speed control**
   
   **Windows:**
   ```bash
   choco install ffmpeg
   ```
   
   **macOS:**
   ```bash
   brew install ffmpeg
   ```
   
   **Linux:**
   ```bash
   sudo apt install ffmpeg
   ```

4. **Run the app**
   ```bash
   streamlit run tts_app.py
   ```

5. **Open your browser** to `http://localhost:8501`

## 📦 Project Structure

```
text-to-speech-app/
│
├── tts_app.py          # Main application file
├── requirements.txt    # Python dependencies
├── packages.txt        # System packages (for Streamlit Cloud)
└── README.md          # This file
```

## 🎯 How to Use

1. **Type your message** in the text input area
2. **Select a language** from the dropdown (default: English)
3. **Adjust the speed** using the slider if needed
4. **Click "🔊 Speak"** to hear your message
5. **Click "🗑️ Clear"** to start a new message

### Adding Custom Phrases

1. Click on **"➕ Add Custom Phrase"** to expand the section
2. Type your frequently used phrase
3. Click **"Add Phrase"**
4. Your phrase will appear as a clickable button
5. Click the button anytime to use that phrase

### Quick Phrases

Click on any pre-loaded phrase button to instantly use it. Includes common greetings and expressions in multiple languages.

## 🌐 Supported Languages

- English (en)
- Hausa (ha)
- Spanish (es)
- French (fr)
- German (de)
- Italian (it)
- Portuguese (pt)
- Chinese (zh)
- Japanese (ja)
- Korean (ko)
- Arabic (ar)
- Hindi (hi)

## 🚀 Deployment to Streamlit Cloud

1. **Push your code to GitHub**
2. **Go to** [share.streamlit.io](https://share.streamlit.io/)
3. **Sign in with GitHub**
4. **Click "New app"**
5. **Select your repository** and the `tts_app.py` file
6. **Click "Deploy!"**

Your app will be live at a URL like: `https://your-username-text-to-speech-app.streamlit.app`

## 📚 Dependencies

- `streamlit` - Web app framework
- `gtts` - Google Text-to-Speech
- `pydub` - Audio processing (optional, for advanced speed control)
- `ffmpeg` - Audio codec (optional, required by pydub)

## 🤝 Contributing

Contributions are welcome! Here are some ways you can help:

- Report bugs
- Suggest new features
- Add more languages
- Improve the UI/UX
- Add more default phrases

## 💡 Use Cases

- **Communication aid** for individuals with speech disabilities
- **Language learning** - hear proper pronunciation
- **Presentations** - convert notes to speech
- **Accessibility** - assist those with reading difficulties
- **Quick announcements** - type and play messages

## 🐛 Troubleshooting

### Audio doesn't play
- Make sure your device volume is turned on
- Check if your browser allows audio autoplay
- Try clicking the play button on the audio player

### Speed adjustment doesn't work
- Install pydub: `pip install pydub`
- Install ffmpeg (see installation instructions above)

### "Module not found" error
- Make sure all packages are installed: `pip install -r requirements.txt`

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created with ❤️ to help make communication more accessible for everyone.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Text-to-speech powered by [gTTS](https://github.com/pndurette/gTTS)
- Inspired by the need to help friends communicate more easily

## 📧 Contact

If you have any questions or suggestions, feel free to open an issue on GitHub.

---

**Made to help bridge communication gaps and make conversations easier for everyone! 🌟**