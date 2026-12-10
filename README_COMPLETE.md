# 🤪 LingoLOL - Learn Languages, Laugh More

A hilarious language learning app with **AI tutors**, **smart lessons**, and **funny memory tricks**. Learn 25+ languages: Hindi, Spanish, Japanese, Swahili, and more!

## ✨ Features

- 📚 **Hand-crafted lessons** with pronunciation & memory tricks
- 🎯 **Smart quizzes** that adapt to your level
- 🤖 **AI tutor** that creates custom lessons by topic
- 💬 **AI chat practice** with real-time correction
- ✍️ **Writing & speaking practice** with feedback
- 📊 **Progress tracking** across all 25+ languages
- 🌍 **Beginner to Fluent** (A1-C2 CEFR levels)
- 📱 **Mobile-ready** (works on phones with Capacitor)
- ☀️ **Offline lessons** (structured lessons work without AI)
- 🔐 **Private accounts** with email or phone login

## 🚀 Quick Start

### Local Development (5 min)

```bash
# 1. Clone
git clone https://github.com/swathi233/language-learning-.git
cd language-learning-

# 2. Create environment
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate on Windows

# 3. Install
pip install -r requirements.txt

# 4. Configure (get a free API key)
cp .env.example .env
# Edit .env and add your API key from:
#   - https://console.groq.com (Groq - free, recommended)
#   - https://ai.google.dev (Google Gemini - free)

# 5. Run
python check_setup.py  # Verify everything is working
uvicorn main:app --reload
```

✅ Visit **http://localhost:8000**

### Docker

```bash
# Using Docker Compose (requires .env file)
docker-compose up

# Or manual Docker
docker build -t lingolol .
docker run -p 8000:8000 --env-file .env lingolol
```

## 🛠️ Configuration

### Environment Variables (`.env`)

```bash
# Required: Choose at least ONE LLM provider
GROQ_API_KEY=gsk_xxxxxxxxxxxxx          # Free tier: https://console.groq.com
GEMINI_API_KEY=AIzaxxxxxxxxxxxxxxxx     # Free tier: https://ai.google.dev

# Optional
LLM_PROVIDER=groq                        # Which provider to prefer
LLM_MODEL=llama-3.3-70b-versatile       # Override model name
DB_PATH=/path/to/users.db               # Custom database location
```

**How to get API keys:**

| Provider | Free Tier | Link | Setup |
|----------|-----------|------|-------|
| **Groq** | 🟢 Yes (10k/min) | https://console.groq.com | Sign up → Create API key → Copy to .env |
| **Gemini** | 🟢 Yes (1.5M/day) | https://ai.google.dev | Sign up → "Get API key" → Copy to .env |

## ❓ Troubleshooting

### "API key rejected" / "Service is sleeping"

```bash
# 1. Check .env file exists
ls .env

# 2. Verify your API key is correct (no extra spaces)
cat .env | grep GROQ_API_KEY

# 3. Test the setup
python check_setup.py

# 4. If Groq is down, it auto-falls back to Gemini (and vice versa)
```

### "ModuleNotFoundError: No module named 'fastapi'"

```bash
# Activate virtual environment and install deps
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

### "Port 8000 is already in use"

```bash
# Run on a different port
uvicorn main:app --reload --port 8001
```

Then visit http://localhost:8001

### Database "already exists" error

```bash
# Delete and recreate
rm users.db
# Restart the app - it will auto-create on first run
```

### "No usable model" error

This means both Groq and Gemini are failing. Check:
- API keys are valid: https://console.groq.com and https://ai.google.dev
- API keys have no extra spaces in `.env`
- Rate limits haven't been hit (wait a minute and retry)
- Both providers are down (unlikely) - check their status pages

**AI-free mode:** Structured lessons (📚) still work without API keys!

## 📂 Project Structure

```
language-learning-/
├── main.py              # FastAPI backend (all routes, auth, AI calls)
├── lessons.py           # 25+ languages with lesson data
├── ui.html              # Main web interface
├── requirements.txt     # Python dependencies
├── .env.example         # Configuration template
├── check_setup.py       # Health check tool
├── Dockerfile           # Container config
├── docker-compose.yml   # Docker Compose for easy setup
├── SETUP.md             # Detailed setup guide
└── users.db             # SQLite (auto-created)
```

## 📡 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Load web interface |
| `/api/languages` | GET | List all 25+ languages |
| `/api/lesson/{lang}` | GET | Get 8 beginner words |
| `/api/quiz/{lang}` | GET | Get a quiz question |
| `/api/ai/lesson` | POST | Custom AI lesson by topic |
| `/api/ai/chat` | POST | AI conversation practice |
| `/api/auth/register` | POST | Sign up with email/phone |
| `/api/auth/login` | POST | Log in |
| `/api/me/progress` | GET | Get saved progress |
| `/api/me/progress` | PUT | Save progress |

## 🌍 Supported Languages

**Indian Languages:** Hindi, Tamil, Telugu, Bengali, Marathi, Urdu, Gujarati, Kannada, Odia, Malayalam, Punjabi, Assamese, Maithili, Santali, Kashmiri, Nepali, Sindhi, Konkani, Dogri, Manipuri, Bodo, Sanskrit (22 total)

**International:** English, Spanish, French, German, Japanese, Korean, Chinese (Mandarin), Arabic, Portuguese, Russian, Italian, Turkish, Dutch, Swedish, Norwegian, Danish, Finnish, Greek, Hebrew, Persian, Thai, Vietnamese, Indonesian, Malay, Filipino, Sinhala, Polish, Ukrainian, Czech, Romanian, Hungarian, Swahili, Latin (32 total)

**Total: 54 languages** ✨

## 🎓 Learning Levels (CEFR)

- **A1 Beginner** - Greetings, food, family
- **A2 Elementary** - Shopping, directions, daily life  
- **B1 Intermediate** - Travel, work, opinions
- **B2 Upper-Intermediate** - News, debating, job interviews
- **C1 Advanced** - Culture, negotiation, idioms
- **C2 Fluent** - Native-speed conversation, literature

## 🔑 Key Concepts

### Hand-written vs AI-generated Cards

- **Hand-written** (📚 Lessons): 50-60 words per language, written by humans, works offline
- **AI-generated** (🤖 AI Lessons): Custom topics, real-time, requires LLM API key

### Authentication

- Email or phone + password
- Credentials stored hashed with PBKDF2 in SQLite
- Sessions use secure tokens

### Offline Support

- Service Worker caches assets (UI, icons, etc.)
- Hand-written lessons available offline  
- AI features (chat, custom lessons) require internet

## 🚢 Deployment

### Heroku / Render

```bash
# Set environment variables in dashboard, then:
git push heroku main
```

### Railway / Fly.io

```bash
# Docker auto-deploys with environment variables set in dashboard
git push  # Triggers auto-deploy
```

### Self-hosted (VPS)

```bash
# Install Python, clone repo, run:
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export GROQ_API_KEY=...
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🤝 Contributing

Found a bug? Want to add a language or feature?

1. Fork the repo
2. Create a branch: `git checkout -b feature/my-feature`
3. Make changes
4. Test: `python check_setup.py` && `uvicorn main:app --reload`
5. Commit: `git commit -m "Add my feature"`
6. Push: `git push origin feature/my-feature`
7. Open a Pull Request

**Add a language:** Edit `lessons.py`, add your cards, test with the quiz!

## 📜 License

ISC License - See LICENSE file

## 🎯 Roadmap

- [ ] Speech recognition (voice input)
- [ ] Spaced repetition scheduling
- [ ] Leaderboard & streaks
- [ ] Mobile app (iOS/Android native)
- [ ] Browser extension for page translation
- [ ] User-generated content (community lessons)
- [ ] Integration with vocabulary apps

## 🙋 Support

- **Issues:** https://github.com/swathi233/language-learning-/issues
- **API Keys Trouble?**
  - Groq: https://console.groq.com/keys
  - Gemini: https://ai.google.dev/
- **Still stuck?** Run `python check_setup.py` and share the output!

---

**Happy Learning! 🎉** May your word recall be funny, your pronunciation be terrible, and your confidence be huge.
