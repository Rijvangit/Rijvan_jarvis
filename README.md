# Jarvis - Voice & Text Assistant

Jarvis is a Python-based virtual assistant that helps perform various automated tasks such as telling time and date, fetching information from Wikipedia, searching Google, playing YouTube videos, telling jokes, and speaking responses using text-to-speech engine.

## Features
- 🕒 **Time & Date**: Check current time and date.
- 📖 **Wikipedia Queries**: Search for quick information about topics.
- 🌐 **Web Navigation**: Open YouTube and Google directly.
- 🔍 **Google Search**: Perform automated Google searches via `pywhatkit`.
- 🎵 **YouTube Music/Video Playback**: Play requested songs directly on YouTube.
- 😂 **Jokes**: Tell random jokes using `pyjokes`.
- 🗣️ **Text-to-Speech Output**: Speaks out responses using `pyttsx3`.

## Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Rijvangit/Rijvan_jarvis.git
   cd Rijvan_jarvis
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv jarvisenv
   source jarvisenv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the assistant script:
```bash
python Jarvis.py
```

Type commands such as:
- `time`
- `date`
- `who is Albert Einstein`
- `open youtube`
- `play Bohemian Rhapsody`
- `joke`
- `exit`
