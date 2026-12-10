# ✅ Language Learning App - Setup Checklist

## Pre-Flight Check (Before Starting)

- [ ] Python 3.9+ installed
- [ ] Git installed (optional but recommended)
- [ ] Text editor ready (VS Code, PyCharm, etc.)
- [ ] Internet connection (for API keys)

---

## Installation Steps

### Step 1: Get the Code
```bash
git clone https://github.com/swathi233/language-learning-.git
cd language-learning-
```

### Step 2: One-Click Setup (Choose One)

#### **Windows Users:**
```bash
start.bat
```
✅ Creates venv  
✅ Installs packages  
✅ Sets up .env  
✅ Runs checks  
✅ Starts app  

#### **macOS/Linux Users:**
```bash
bash start.sh
```

#### **Docker Users:**
```bash
cp .env.example .env
# Edit .env
docker-compose up
```

### Step 3: Get Free API Key
Choose **at least ONE** (both recommended):

**[ ] Groq**
1. Go to https://console.groq.com
2. Sign up
3. Create API key
4. Copy to .env: `GROQ_API_KEY=gsk_xxxxx`

**[ ] Gemini**
1. Go to https://ai.google.dev
2. Click "Get API key"
3. Copy to .env: `GEMINI_API_KEY=AIzaxxxxx`

### Step 4: Verify Setup
```bash
python check_setup.py
```

Expected output:
```
✅ Python 3.11
✅ fastapi
✅ uvicorn
✅ .env file exists
✅ GROQ_API_KEY configured
✅ main.py imports successfully
✅ Database works
```

### Step 5: Visit App
Open browser → **http://localhost:8000**

---

## Troubleshooting Checklist

### App Won't Start

- [ ] Is Python 3.9+? Run: `python --version`
- [ ] Is venv activated?
  - Windows: `venv\Scripts\activate`
  - macOS/Linux: `source venv/bin/activate`
- [ ] Are packages installed? Run: `pip install -r requirements.txt`
- [ ] Run health check: `python check_setup.py`

### "API key rejected"

- [ ] Does .env exist? Run: `cat .env` (or `type .env` on Windows)
- [ ] Is API key correct? (no extra spaces)
- [ ] Run health check: `python check_setup.py`
- [ ] Try different provider (Groq vs Gemini)
- [ ] Get new key from provider's dashboard

### "Port 8000 is in use"

```bash
uvicorn main:app --reload --port 8001
```
Then visit: http://localhost:8001

### "Module not found" error

```bash
# Activate venv first!
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Then install
pip install -r requirements.txt
```

### Database issues

```bash
rm users.db  # or: del users.db on Windows
# App recreates it on startup
```

---

## Verification Steps

After setup, verify everything works:

**[ ] Can I see the app?**
- Visit http://localhost:8000
- See language selector?
- See buttons: Lesson, Quiz, AI Lesson?

**[ ] Can I load a lesson?**
- Select a language
- Click "📚 Lesson"
- See words with pronunciation?

**[ ] Can I use AI features?**
- Click "🤖 AI Lesson"
- Enter a topic (e.g., "food")
- See AI-generated lesson?

**[ ] Can I register?**
- Scroll down
- Enter email/phone + password
- Click register
- Got a login token?

---

## Common Configurations

### I want to use a different port
```bash
uvicorn main:app --reload --port 3000
# Visit http://localhost:3000
```

### I want to use only one API provider
Edit `.env` and keep only one key:
```ini
GROQ_API_KEY=your_key
# Remove or comment out GEMINI_API_KEY
```

### I want to change the database location
Edit `.env`:
```ini
DB_PATH=/custom/path/users.db
```

### I want to run with Docker
```bash
docker-compose up
# That's it! No venv, no pip install needed
```

---

## Development Workflow

If you're contributing/modifying code:

1. **Activate venv**
   ```bash
   source venv/bin/activate  # macOS/Linux
   # or
   venv\Scripts\activate  # Windows
   ```

2. **Make your changes** in code

3. **Run health check**
   ```bash
   python check_setup.py
   ```

4. **Test the app**
   ```bash
   uvicorn main:app --reload
   ```
   Changes auto-reload!

5. **Test specific endpoints** (optional)
   ```bash
   curl http://localhost:8000/api/languages
   ```

---

## Deployment Checklist

### Before Deploying

- [ ] All tests pass: `python check_setup.py`
- [ ] App runs locally: `uvicorn main:app --reload`
- [ ] No errors in console
- [ ] API keys work (both Groq and Gemini tested)

### Deploying to Heroku

```bash
# 1. Install Heroku CLI
# 2. Login
heroku login

# 3. Create app
heroku create your-app-name

# 4. Set environment variables
heroku config:set GROQ_API_KEY=your_key
heroku config:set GEMINI_API_KEY=your_key

# 5. Deploy
git push heroku main

# 6. View logs
heroku logs --tail
```

### Deploying to Railway / Render / Fly.io

1. Connect GitHub repo
2. Set environment variables in dashboard
3. Deploy! (auto-deploys on git push)

---

## Documentation Reference

| Document | When to Read |
|----------|--------------|
| **QUICK_REFERENCE.md** | Need a quick command? Start here |
| **SETUP.md** | Full setup walkthrough |
| **README_COMPLETE.md** | Features, API docs, all details |
| **IMPROVEMENTS.md** | What was fixed |
| **This checklist** | Installation & troubleshooting |

---

## Getting Help

1. **Run the health check**
   ```bash
   python check_setup.py
   ```
   Share the output!

2. **Check relevant doc**
   - Setup issue? → SETUP.md
   - Deployment issue? → README_COMPLETE.md
   - Quick question? → QUICK_REFERENCE.md

3. **Search GitHub issues**
   https://github.com/swathi233/language-learning-/issues

4. **Create a new issue**
   Include:
   - Output of `python check_setup.py`
   - What you did
   - What error you got
   - Your OS (Windows/macOS/Linux)

---

## Success Indicators

✅ **Setup is good if:**
- [ ] `python check_setup.py` shows all ✅
- [ ] App loads at http://localhost:8000
- [ ] Can select a language
- [ ] Can load a lesson
- [ ] Can see AI lesson (needs API key)

---

## Quick Reference

### Commands

```bash
# Setup
bash start.sh           # macOS/Linux one-click
start.bat               # Windows one-click
python check_setup.py   # Health check

# Running
uvicorn main:app --reload              # Normal run
uvicorn main:app --reload --port 3000  # Different port

# Docker
docker-compose up      # Run with Docker

# Database
rm users.db            # Reset database
```

### URLs

```
App:              http://localhost:8000
API (languages):  http://localhost:8000/api/languages
API (lesson):     http://localhost:8000/api/lesson/spanish
```

### Getting Keys

```
Groq:   https://console.groq.com
Gemini: https://ai.google.dev
```

---

## 🎉 You're Ready!

Once you see ✅ on `python check_setup.py` and the app loads at http://localhost:8000:

**You're done!** 🎓

Pick a language and start learning! 🌍📚

---

**Questions?** Check the docs or run `python check_setup.py` to diagnose! 🔧
