import hashlib
import hmac
import json
import os
import random
import re
import secrets
import sqlite3
import time
from typing import List, Optional
import httpx
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, Response
from pydantic import BaseModel

from lessons import LANGUAGES, LESSONS, ROADMAP, SCENARIOS

app = FastAPI(title="Funny Language Learner")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# ---------- accounts (email or phone + password), progress stored per user ----------
# Use /tmp or /data for writable location in Railway/Docker
# Local dev uses current directory
if os.getenv("RAILWAY_ENVIRONMENT"):
    # Running on Railway
    db_dir = "/data"
    os.makedirs(db_dir, exist_ok=True)
    DB_PATH = os.path.join(db_dir, "users.db")
else:
    # Local development or other environments
    DB_PATH = os.getenv("DB_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db"))


def db():
    con = sqlite3.connect(DB_PATH)
    con.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, ident TEXT UNIQUE, name TEXT, salt TEXT, pw TEXT, progress TEXT DEFAULT '{}')")
    con.execute("CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user_id INTEGER, created REAL)")
    return con


def hash_pw(pw: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt), 200_000).hex()


def normalize_ident(raw: str) -> str:
    raw = raw.strip().lower()
    if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", raw):
        return raw
    digits = re.sub(r"[\s\-()]", "", raw)
    if re.fullmatch(r"\+?\d{8,15}", digits):
        return digits
    raise HTTPException(400, "Enter a valid email or phone number")


def new_session(con, user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    con.execute("INSERT INTO sessions VALUES(?,?,?)", (token, user_id, time.time()))
    con.commit()
    return token


def current_user(authorization: str = Header(default="")) -> int:
    token = authorization.replace("Bearer ", "").strip()
    con = db()
    try:
        row = con.execute("SELECT user_id FROM sessions WHERE token=?", (token,)).fetchone()
    finally:
        con.close()
    if not row:
        raise HTTPException(401, "Please log in again")
    return row[0]


PROTECTED = ("/api/ai/", "/api/lesson/", "/api/quiz/")


@app.middleware("http")
async def require_login(request, call_next):
    """Only logged-in users can use AI/lesson endpoints (protects your LLM key from strangers)."""
    if request.url.path.startswith(PROTECTED) and request.method != "OPTIONS":
        try:
            current_user(request.headers.get("authorization", ""))
        except HTTPException as e:
            return JSONResponse({"detail": e.detail}, status_code=e.status_code)
    return await call_next(request)


class AuthRequest(BaseModel):
    identifier: str
    password: str
    name: str = ""


@app.post("/api/auth/register")
def register(req: AuthRequest):
    ident = normalize_ident(req.identifier)
    if len(req.password) < 6:
        raise HTTPException(400, "Password must be at least 6 characters")
    salt = secrets.token_hex(16)
    con = db()
    try:
        try:
            cur = con.execute("INSERT INTO users(ident,name,salt,pw) VALUES(?,?,?,?)",
                              (ident, req.name.strip()[:40] or ident.split("@")[0], salt, hash_pw(req.password, salt)))
        except sqlite3.IntegrityError:
            raise HTTPException(409, "Account already exists - please log in")
        con.commit()
        return {"token": new_session(con, cur.lastrowid), "name": req.name.strip()[:40] or ident.split("@")[0], "progress": {}}
    finally:
        con.close()


@app.post("/api/auth/login")
def login(req: AuthRequest):
    ident = normalize_ident(req.identifier)
    con = db()
    try:
        row = con.execute("SELECT id,name,salt,pw,progress FROM users WHERE ident=?", (ident,)).fetchone()
        if not row or not hmac.compare_digest(row[3], hash_pw(req.password, row[2])):
            raise HTTPException(401, "Wrong email/phone or password")
        return {"token": new_session(con, row[0]), "name": row[1], "progress": json.loads(row[4] or "{}")}
    finally:
        con.close()


@app.get("/api/me/progress")
def get_progress(uid: int = Depends(current_user)):
    con = db()
    try:
        row = con.execute("SELECT name,progress FROM users WHERE id=?", (uid,)).fetchone()
    finally:
        con.close()
    return {"name": row[0], "progress": json.loads(row[1] or "{}")}


@app.put("/api/me/progress")
def put_progress(data: dict, uid: int = Depends(current_user)):
    blob = json.dumps(data)
    if len(blob) > 200_000:
        raise HTTPException(413, "Too large")
    con = db()
    try:
        con.execute("UPDATE users SET progress=? WHERE id=?", (blob, uid))
        con.commit()
    finally:
        con.close()
    return {"ok": True}

try:
    import local_config as _lc  # optional, git-ignored file for local runs
except ImportError:
    _lc = None


def _key(name: str) -> str:
    val = os.getenv(name) or (getattr(_lc, name, "") if _lc else "")
    return "" if val.startswith("PASTE_") else val.strip()


# name -> (OpenAI-compatible base url, models to try in order, key variable)
# Model names change often; if one is retired the next is tried automatically.
PROVIDERS = {
    "groq":   ("https://api.groq.com/openai/v1",
               ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "llama-3.1-8b-instant", "llama-3.3-70b-versatile"],
               "GROQ_API_KEY"),
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai",
               ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"],
               "GEMINI_API_KEY"),
}
# Any provider with a key is usable. LLM_PROVIDER picks the first choice; the others are automatic backups.
ACTIVE = [p for p, v in PROVIDERS.items() if _key(v[2])]
_first = os.getenv("LLM_PROVIDER", "").lower() or (getattr(_lc, "LLM_PROVIDER", "") if _lc else "").lower()
if _first in ACTIVE:
    ACTIVE.remove(_first)
    ACTIVE.insert(0, _first)
AVAILABLE = bool(ACTIVE)
STYLE = ("You are a hilarious, kind language teacher. Keep answers short (under 150 words), "
         "use emojis, jokes and memory tricks. Always show the word in native script, "
         "romanized pronunciation and English meaning.")


WORKING_MODEL = {}


def call_provider(name: str, messages: list) -> str:
    url, models, key_var = PROVIDERS[name]
    override = os.getenv("LLM_MODEL") if name == ACTIVE[0] else ""
    candidates = [m for m in [override, WORKING_MODEL.get(name)] + models if m]
    candidates = list(dict.fromkeys(candidates))
    last = ""
    for model in candidates:
        r = httpx.post(url + "/chat/completions", headers={"Authorization": f"Bearer {_key(key_var)}"},
                       json={"model": model, "messages": messages}, timeout=60)
        if r.status_code in (401, 403):
            raise RuntimeError(f"{name}: key rejected - check {key_var}")
        if r.status_code == 429:
            raise RuntimeError(f"{name}: rate limit reached")
        if r.status_code in (400, 404):  # model retired / not available for this key: try the next one
            last = f"{name} {model}: {r.text[:120]}"
            continue
        if r.status_code != 200:
            raise RuntimeError(f"{name} error {r.status_code}: {r.text[:150]}")
        WORKING_MODEL[name] = model
        return r.json()["choices"][0]["message"]["content"] or ""
    raise RuntimeError(last or f"{name}: no usable model")


def ask_ai(prompt: str, system: str = STYLE, history: Optional[list] = None) -> str:
    if not AVAILABLE:
        return "AI is sleeping 😴 (add GROQ_API_KEY or GEMINI_API_KEY). Structured lessons still work!"
    messages = [{"role": "system", "content": system}] + (history or []) + [{"role": "user", "content": prompt}]
    errors = []
    for name in ACTIVE:
        try:
            return call_provider(name, messages)
        except (RuntimeError, httpx.HTTPError, KeyError, IndexError) as e:
            errors.append(str(e) or name)
    raise HTTPException(502, " | ".join(errors))


@app.get("/api/ai/provider")
def provider_info():
    return {"order": ACTIVE}


def card(c):
    return {"word": c[0], "meaning": c[1], "pronunciation": c[2], "funny_tip": c[3]}


CARD_CACHE = {}


def get_cards(lang: str, base: str = "English"):
    """Hand-written English-based cards if we have them, otherwise AI-generated (cached) in the learner's language."""
    if lang not in LANGUAGES:
        raise HTTPException(404, "Language not found")
    if lang in LESSONS and base == "English":
        return list(LESSONS[lang])
    key = (lang, base)
    if key in CARD_CACHE:
        return CARD_CACHE[key]
    if not AVAILABLE:
        raise HTTPException(503, "Add an AI key to unlock AI words for this language")
    name = LANGUAGES[lang]["name"]
    system = "You output only valid JSON, no markdown fences."
    prompt = (f"Give 8 essential beginner {name} words/phrases (hello, thank you, water, food, friend, yes, no, please). "
              f"Return a JSON array of objects with keys: word (in {name} native script), meaning (in {base}), "
              f"pronunciation (written so a {base} speaker can read it), funny_tip (a short funny memory trick written in {base}).")
    for _ in range(2):
        text = ask_ai(prompt, system).strip()
        start, end = text.find("["), text.rfind("]")
        try:
            data = json.loads(text[start:end + 1])
            cards = [(d["word"], d["meaning"], d["pronunciation"], d["funny_tip"]) for d in data]
            if len(cards) >= 4:
                CARD_CACHE[key] = cards
                return cards
        except (ValueError, KeyError, TypeError):
            continue
    raise HTTPException(502, "AI could not make words, try again")


@app.get("/api/languages")
def languages():
    return LANGUAGES


@app.get("/api/lesson/{lang}")
def lesson(lang: str, base: str = "English"):
    return [card(c) for c in get_cards(lang, base)]


@app.get("/api/quiz/{lang}")
def quiz(lang: str, base: str = "English"):
    cards = get_cards(lang, base)
    answer = random.choice(cards)
    options = random.sample([c[1] for c in cards if c[1] != answer[1]], min(3, len(cards) - 1)) + [answer[1]]
    random.shuffle(options)
    return {"word": answer[0], "pronunciation": answer[2], "options": options, "answer": answer[1]}


class AIRequest(BaseModel):
    language: str
    topic: str = "greetings"
    level: str = "A1 Beginner"
    base: str = "English"


@app.get("/api/roadmap")
def roadmap():
    return {"levels": ROADMAP, "scenarios": SCENARIOS}


@app.post("/api/ai/lesson")
def ai_lesson(req: AIRequest):
    return {"text": ask_ai(
        f"The learner speaks {req.base} and is learning {req.language}. Create a {req.level} (CEFR) {req.language} mini-lesson on '{req.topic}', "
        f"explained in {req.base}: "
        f"1) 5 words/phrases ({req.language} native script, pronunciation, {req.base} meaning) with a joke or memory trick each, "
        f"2) 2 example sentences matching the level (with {req.base} translation), 3) one fun challenge question. "
        f"Use more {req.language} and less {req.base} as the level rises.")}


class ChatRequest(BaseModel):
    language: str
    message: str
    level: str = "A1 Beginner"
    scenario: str = "Casual chat"
    base: str = "English"
    history: List[dict] = []


@app.post("/api/ai/chat")
def ai_chat(req: ChatRequest):
    lv = req.level[:2].upper()
    pace = {"A1": "Use very short, simple sentences and common words only.",
            "A2": "Use simple everyday sentences.",
            "B1": "Use natural but clear sentences; mix in a few new words.",
            "B2": "Speak naturally with some idioms; keep it fluent.",
            "C1": "Speak like an educated native: idioms, nuance, humour, no hand-holding.",
            "C2": "Speak exactly like a native: slang, wordplay, cultural references, full speed."}.get(lv, "")
    system = (f"You are a funny native {req.language} speaker role-playing: '{req.scenario}'. The learner speaks {req.base} and is {req.level} (CEFR) in {req.language}. {pace} "
              f"Reply in {req.language} at their level (add pronunciation and a short {req.base} translation for A1-B1 only; "
              f"B2+ use almost no {req.base}). After your reply, add a line starting with '✏️' correcting any mistakes "
              f"in the learner's last message, explained in {req.base}. End by asking a follow-up question to keep them talking. Max 100 words.")
    history = [{"role": h["role"], "content": h["content"]} for h in req.history[-10:]
               if h.get("role") in ("user", "assistant")]
    return {"text": ask_ai(req.message, system, history)}


class GradeRequest(BaseModel):
    language: str
    target: str = ""
    spoken: str
    level: str = "A1 Beginner"
    base: str = "English"


@app.post("/api/ai/grade")
def ai_grade(req: GradeRequest):
    system = (f"You are a supportive, funny pronunciation and grammar coach. Reply in {req.base}. The FIRST line must be exactly 'Score: X/10'. "
              "Then: what was good, what to fix, and a tip. Max 70 words.")
    goal = f"The learner should say: '{req.target}'. " if req.target else "The learner spoke freely. "
    return {"text": ask_ai(f"{goal}Speech recognition heard ({req.language}, {req.level}): '{req.spoken}'.", system)}


class WriteRequest(BaseModel):
    language: str
    text: str
    prompt: str = ""
    level: str = "A1 Beginner"
    base: str = "English"


@app.post("/api/ai/write")
def ai_write(req: WriteRequest):
    system = (f"You are a kind, funny {req.language} writing tutor. The learner is {req.level} (CEFR) and speaks {req.base}. "
              f"Reply in {req.base} using exactly this format: 'Score: X/10' on the first line, then '✅ Good:' (1-2 points), "
              f"'✏️ Corrected:' (the full text corrected in {req.language}), '💡 Why:' (the key mistakes explained simply), "
              f"'🚀 Level up:' (one more natural/advanced way to say it). Max 180 words.")
    task = f"Writing task: {req.prompt}\n" if req.prompt else ""
    return {"text": ask_ai(f"{task}Learner wrote: {req.text[:1500]}", system)}


KINDS = {
    "idioms": "Teach 5 idioms, proverbs or slang expressions natives really use. For each: native script, pronunciation, literal meaning, real meaning, an example sentence and a funny memory trick.",
    "news": "Write a short (120-150 words) news-style article on an interesting everyday topic. Then give 5 key vocabulary words from it with meanings, and 3 comprehension questions (answers at the end).",
    "grammar": "Give a grammar deep-dive on one tricky point that learners at this level struggle with. Explain the rule simply, show a table or pattern, 4 examples with translations, common mistakes, and 3 practice sentences (answers at the end).",
    "story": "Write a funny short story (100-130 words) with 6 highlighted new words, then 3 questions about it.",
}


@app.post("/api/ai/advanced")
def ai_advanced(req: AIRequest):
    kind = KINDS.get(req.topic, KINDS["idioms"])
    return {"text": ask_ai(
        f"The learner speaks {req.base} and is learning {req.language} at {req.level} (CEFR). {kind} "
        f"Write the content in {req.language} (native script) matched to the level; explanations in {req.base}, "
        f"but use less {req.base} as the level rises.")}


@app.get("/api/ai/test/{lang}")
def placement_test(lang: str, level: str = "A1 Beginner", base: str = "English"):
    system = ("You are a language examiner. Output exactly 5 numbered multiple-choice questions with options A-D, "
              f"then an answer key at the end. Give instructions in {base}.")
    return {"text": ask_ai(f"Make a {level} (CEFR) {lang} test for a {base} speaker. Questions must be in {lang} where level allows.", system)}


BASE = os.path.dirname(os.path.abspath(__file__))


@app.get("/")
def home():
    return FileResponse(os.path.join(BASE, "ui.html"))


ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#7c3aed"/>'
        '<text x="256" y="330" font-size="280" text-anchor="middle">🤪</text></svg>')


@app.get("/icon.svg")
def icon():
    return Response(ICON, media_type="image/svg+xml")


@app.get("/manifest.json")
def manifest():
    return JSONResponse({
        "name": "LingoLOL", "short_name": "LingoLOL", "start_url": "/", "scope": "/",
        "display": "standalone", "orientation": "portrait",
        "background_color": "#f5f3ff", "theme_color": "#7c3aed",
        "icons": [{"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable"}],
    })


SW = """
const C='lol-v1';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['/','/icon.svg'])));self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).pathname.startsWith('/api/'))return;
  e.respondWith(fetch(e.request).then(r=>{const k=r.clone();caches.open(C).then(c=>c.put(e.request,k));return r})
    .catch(()=>caches.match(e.request)));
});
"""


@app.get("/sw.js")
def service_worker():
    return Response(SW, media_type="application/javascript")


# Entry point for Railway / direct execution
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, log_level="info")
