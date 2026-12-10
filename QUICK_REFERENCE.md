# 🤪 LingoLOL - Quick Reference Guide

## 🚀 Get Running in 30 Seconds

### Windows
```bash
start.bat
```
Or manually:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your API key
uvicorn main:app --reload
```

### macOS / Linux
```bash
bash start.sh
```
Or manually:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API key
uvicorn main:app --reload
```

### Docker
```bash
cp .env.example .env
# Edit .env
docker-compose up
```

---

## 🔑 Get Free API Keys

| Provider | Link | Setup | Free Tier |
|----------|------|-------|-----------|
| **Groq** | https://console.groq.com | Sign up → API Keys → Copy | 10k/min |
| **Gemini** | https://ai.google.dev | Sign up → "Get API key" → Copy | 1.5M/day |

Add to `.env`:
```ini
GROQ_API_KEY=gsk_xxxxx
GEMINI_API_KEY=AIzaxxxxx
```

---

## 🔍 Check Setup

```bash
python check_setup.py
```

Output:
```
✅ Python 3.11
✅ fastapi
✅ uvicorn
✅ .env file exists
✅ API keys configured
✅ All files present
```

---

## 📚 Documentation

| File | What It Contains |
|------|------------------|
| **SETUP.md** | 5-min quick start + troubleshooting |
| **README_COMPLETE.md** | Features, API docs, languages, deployment |
| **IMPROVEMENTS.md** | What was fixed |
| **This file** | Quick reference |
| **.env.example** | Configuration template |

---

## 🌐 Visit App

```
http://localhost:8000
```

---

## 🎯 Features

- 📚 Lessons (25+ languages, 54 total)
- 🎯 Quizzes
- 🤖 AI chat practice
- ✍️ Writing feedback
- 🎤 Speaking practice
- 📊 Progress tracking
- 🔐 Private accounts

---

## ⚠️ Common Issues

### "API key rejected"
```bash
# 1. Check .env exists
cat .env

# 2. Verify key is correct (no extra spaces)
# 3. Get a new key from:
#    - https://console.groq.com (Groq)
#    - https://ai.google.dev (Gemini)
```

### "Port 8000 in use"
```bash
uvicorn main:app --reload --port 8001
# Then visit http://localhost:8001
```

### "Module not found"
```bash
source venv/bin/activate  # Activate env first!
pip install -r requirements.txt
```

### "Database error"
```bash
rm users.db
# App recreates it on startup
```

---

## 📂 Files

```
language-learning-/
├── main.py              ← Backend (FastAPI)
├── lessons.py           ← Language data
├── ui.html              ← Web interface
├── requirements.txt     ← Python packages
├── .env.example         ← Configuration template
├── check_setup.py       ← Health check tool
├── start.sh             ← Linux/Mac startup
├── start.bat            ← Windows startup
├── Dockerfile           ← Container image
├── docker-compose.yml   ← Docker dev setup
├── SETUP.md             ← Setup guide
├── README_COMPLETE.md   ← Full documentation
└── users.db             ← Database (auto-created)
```

---

## 🚢 Deploy

### Heroku
```bash
heroku create
heroku config:set GROQ_API_KEY=your_key
heroku config:set GEMINI_API_KEY=your_key
git push heroku main
```

### Docker (any cloud)
```bash
docker build -t lingolol .
docker run -p 8000:8000 --env-file .env lingolol
```

### Railway / Render / Fly.io
1. Connect GitHub repo
2. Set env vars in dashboard
3. Deploy (auto-deploys on push)

---

## 🆘 Get Help

1. Run: `python check_setup.py` (shows what's wrong)
2. Check: **SETUP.md** (troubleshooting section)
3. Check: **README_COMPLETE.md** (FAQ)
4. Share: Output of `python check_setup.py` on GitHub issues

---

## 🎓 Languages (Examples)

🇮🇳 Hindi, Bengali, Tamil, Telugu, Marathi, Punjabi...
🇪🇸 Spanish, 🇫🇷 French, 🇩🇪 German, 🇯🇵 Japanese, 🇷🇺 Russian...
🇸🇦 Arabic, 🇵🇹 Portuguese, 🇮🇹 Italian, 🇰🇷 Korean, 🇹🇭 Thai...

**Total: 54 languages** ✨

---

## 💡 Tips

- 📚 Lessons work **offline** (don't need internet)
- 🤖 AI features need API key (but it's **free**)
- 📊 Progress saves in database
- 🌐 Responsive design (works on phone!)
- 🔐 Accounts are private (email/phone + password)

---

## ✨ Ready to Learn?

```bash
bash start.sh    # macOS/Linux
# or
start.bat        # Windows
# or
docker-compose up  # Docker

# Then visit: http://localhost:8000
# 🤪 Start learning!
```

---

**Happy Learning! May your vocabulary grow and your accent improve!** 🌍🎓
