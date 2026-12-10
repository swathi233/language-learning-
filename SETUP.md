# LingoLOL Setup Guide 🤪

Learn languages, laugh more! This guide will help you get the app running locally.

## Prerequisites

- **Python 3.9+** (check with `python --version`)
- **Node.js 18+** (for Capacitor mobile builds, optional for web)
- **Git** (for cloning/version control)

## Quick Start (5 minutes)

### 1. Clone & Install

```bash
# Clone the repository
git clone https://github.com/swathi233/language-learning-.git
cd language-learning-

# Create a Python virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up API Keys

The app uses AI for generating lessons and chat. Choose at least ONE provider:

**Option A: Groq (Recommended - Free tier with high limits)**
1. Go to https://console.groq.com
2. Sign up and create an API key
3. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env  # macOS/Linux
   # or
   copy .env.example .env  # Windows
   ```
4. Add your key to `.env`:
   ```
   GROQ_API_KEY=gsk_xxxxxxxxxxxxx
   ```

**Option B: Gemini (Free tier from Google)**
1. Go to https://ai.google.dev
2. Create an API key
3. Add to `.env`:
   ```
   GEMINI_API_KEY=AIzaxxxxxxxxxxxxxxxx
   ```

**You can use both!** The app will automatically fall back to the other if one fails.

### 3. Run the App

```bash
# Start the FastAPI server
uvicorn main:app --reload

# The app will be at http://localhost:8000
```

✅ **Done!** You should see a colorful interface with language selection, lessons, quizzes, and AI chat.

## Troubleshooting

### "API Key rejected" / "Service is sleeping"

- Make sure your `.env` file exists in the project root
- Check that your API key is correct (no extra spaces)
- For Groq: Visit https://console.groq.com to verify your key
- For Gemini: Visit https://ai.google.dev to generate a new key

### "ModuleNotFoundError: No module named 'fastapi'"

```bash
# Make sure your virtual environment is activated, then:
pip install -r requirements.txt
```

### "Port 8000 is already in use"

```bash
# Run on a different port:
uvicorn main:app --reload --port 8001
```

Then visit http://localhost:8001

### Database error

The app creates `users.db` automatically on first run. If you have issues:

```bash
# Delete it and let it recreate
rm users.db  # macOS/Linux
# or
del users.db  # Windows

# Then restart the app
```

## Project Structure

```
language-learning-/
├── main.py              # FastAPI backend (all routes & logic)
├── lessons.py           # Lesson data (25+ languages)
├── ui.html              # Web interface (lessons, quizzes, AI chat)
├── index.html           # Alternative interface
├── requirements.txt     # Python dependencies
├── package.json         # Node.js dependencies (for Capacitor)
├── Procfile             # Deployment config (Heroku/Render)
├── users.db             # SQLite database (auto-created)
├── .env.example         # Template for environment variables
└── android/             # Capacitor Android project (optional)
```

## Features

✨ **What You Can Do:**

- 📚 **Lessons** - Structured vocabulary with pronunciation & memory tricks
- 🎯 **Quizzes** - Multiple-choice word games
- 🤖 **AI Lessons** - Generate custom lessons by topic
- 💬 **AI Chat** - Practice conversation with an AI tutor
- ✍️ **Writing Practice** - Get feedback on writing
- 🎤 **Speaking Practice** - Pronunciation grading
- 📊 **Progress Tracking** - Save your learning progress
- 🌍 **25+ Languages** - Hindi, Spanish, Japanese, Swahili, and more!

## Deployment

### Heroku / Render

The `Procfile` is already configured:

```bash
# Using Heroku CLI:
heroku create
heroku config:set GROQ_API_KEY=your_key_here
heroku config:set GEMINI_API_KEY=your_key_here
git push heroku main
```

### Docker

```bash
# Build & run with Docker
docker build -t lingolol .
docker run -p 8000:8000 -e GROQ_API_KEY=your_key lingolol
```

## Contributing

Found a bug? Want to add a language? Open an issue or PR!

## License

ISC License - See GitHub repo

---

**Happy learning! 🎉** If you get stuck, check the GitHub issues: https://github.com/swathi233/language-learning-/issues
