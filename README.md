# LingoLOL 🤪 - funny, free language learning

Languages: Hindi, Tamil, Telugu, Bengali, Spanish, French, Japanese, German (add more in `lessons.py`).

## Accounts (email or phone + password)
Users sign up with an email or phone number and a password; XP, streak, languages and lesson progress are saved per user on the server and follow them to any device. AI/lesson endpoints require login, so strangers can't burn your LLM key.
- Data is stored in SQLite at `DB_PATH` (default `users.db` next to `main.py`).
- **Railway:** the disk is wiped on every redeploy, so add a **Volume** (service -> Settings -> Volumes, mount path `/data`) and set variable `DB_PATH=/data/users.db`. Without it, accounts disappear on redeploy.
- No SMS/email verification yet (phone OTP needs a paid SMS provider such as Twilio, or Firebase Auth). Passwords are salted PBKDF2 hashes.

## Where to put your API key and choose the LLM
It is read from environment variables (never paste keys into code you push to GitHub).

| Variable | Meaning |
|---|---|
| `GROQ_API_KEY` | Llama models (free) |
| `GEMINI_API_KEY` | Google Gemini (free tier) |
| `LLM_PROVIDER` | first choice: `groq` or `gemini` |
| `LLM_MODEL` | optional model override for the first-choice provider |

Set one or several keys. Providers with a key are used in order and the rest act as automatic backups.

- **Railway:** project -> your service -> **Variables** -> New Variable. Redeploys automatically.
- **Local (PowerShell):** `$env:LLM_API_KEY="your_key"` then `uvicorn main:app --reload` (same window).
- **Notebook:** `os.environ['GROQ_API_KEY']` in the 2nd code cell.

Provider examples (key + `LLM_BASE_URL` + `LLM_MODEL`):
- Groq (free): key from console.groq.com, defaults above, or `llama-3.1-8b-instant` for speed.
- Gemini (free tier): `https://generativelanguage.googleapis.com/v1beta/openai`, model `gemini-2.0-flash`.
- OpenRouter: `https://openrouter.ai/api/v1`, model e.g. `meta-llama/llama-3.3-70b-instruct:free`.
- OpenAI: `https://api.openai.com/v1`, model `gpt-4o-mini`.
- Ollama (local, no key): `http://localhost:11434/v1`, model `llama3.1`, any key text.

## Learning path (beginner -> fluent)
Six CEFR levels (A1 to C2), five topics each, in `ROADMAP` in `lessons.py`.
- **Words**: structured funny cards with 🔊 listen and 🎤 pronunciation grading.
- **AI Lesson**: LLM builds a lesson for the chosen level + topic (less English as the level rises).
- **Level Test**: LLM-made 5-question quiz to check you before moving up.
- **Speak & chat**: role-play scenarios (restaurant, interview, market...) with memory, spoken replies and live grammar corrections. This is what builds fluency.
- **XP + streaks** are saved in the browser.
Speech input needs Chrome/Edge (also works in Android Chrome).

Change the LLM with env vars: `GROQ_MODEL` (default `llama-3.3-70b-versatile`).

## 1. Notebook (first step)
1. `pip install -r requirements.txt`
2. Open `lingolol.ipynb` in VS Code/Jupyter, run cells top to bottom.
3. Optional AI: free key at https://console.groq.com -> paste into the 2nd code cell.

## 2. Run the web app locally
```
pip install -r requirements.txt
set GROQ_API_KEY=your_key      (PowerShell: $env:GROQ_API_KEY="your_key")
uvicorn main:app --reload
```
Open http://127.0.0.1:8000

## 3. Deploy to Railway
1. Push this folder to a GitHub repo (the folder with `main.py` at the root).
2. railway.app -> New Project -> Deploy from GitHub repo.
3. Variables tab: add `GROQ_API_KEY`.
4. Settings -> Networking -> Generate Domain. Done! (`Procfile` sets the start command.)

## 4. Android app
Do this AFTER Railway is live. Create the Android project in a SEPARATE folder (not inside this one, so Railway doesn't see a package.json). Needs Node.js 18+ and Android Studio.

```
mkdir lingolol_android; cd lingolol_android
npm init -y
npm i @capacitor/core @capacitor/cli @capacitor/android
mkdir www
echo "<html><body>Loading...</body></html>" > www\index.html
npx cap init LingoLOL com.yourname.lingolol --web-dir www
```
Edit the generated `capacitor.config.json` to:
```
{
  "appId": "com.yourname.lingolol",
  "appName": "LingoLOL",
  "webDir": "www",
  "server": { "url": "https://YOUR-APP.up.railway.app", "cleartext": false }
}
```
Then:
```
npx cap add android
npx cap sync
npx cap open android
```
In Android Studio wait for Gradle sync, pick an emulator/phone, press Run. For a release APK: Build -> Generate Signed Bundle / APK.

Mic (speaking practice): the browser speech API does not work inside Android WebView. Add the native plugin:
```
npm i @capacitor-community/speech-recognition
npx cap sync
```
and add `<uses-permission android:name="android.permission.RECORD_AUDIO" />` to `android/app/src/main/AndroidManifest.xml`. Then `listenOnce()` in `app.html` must call the plugin instead of `webkitSpeechRecognition` (ask me and I'll wire it in). Typing, quiz, AI lessons and chat all work without it.

Quick alternative with no Android Studio: open the Railway URL in Chrome on Android -> menu -> "Add to Home screen".

## Free models you can use
- AI tutor: Groq (Llama 3.3 70B, free tier), Google Gemini (free tier, great for Indian languages), OpenRouter free models, or local Ollama (llama3.1, qwen2.5, gemma2).
- Speech: browser built-in Web Speech API (used here, free); later Whisper (speech-to-text), Piper/Coqui TTS.
- Translation: AI4Bharat IndicTrans2 for Indian languages, Meta NLLB-200 for 200+ languages.
