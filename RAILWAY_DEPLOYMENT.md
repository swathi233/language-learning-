# 🚀 Railway Deployment Guide - Language Learning App

## ✅ All Fixes Applied

Your app has been updated with Railway-compatible configuration:

1. **main.py** - Added proper entry point + Railway detection
2. **Dockerfile** - Fixed health checks + added curl
3. **docker-compose.yml** - Updated for local testing

---

## 🚀 Deploy to Railway (5 Steps)

### **Step 1: Create Railway Project**
1. Go to https://railway.app
2. Sign in with GitHub
3. Create new project → Select "GitHub repo"
4. Choose your `language-learning-` repository

### **Step 2: Configure Environment Variables**
In Railway dashboard → Variables:

```
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
GEMINI_API_KEY=AIzaxxxxxxxxxxxxxxxx
```

**Do NOT set:**
- `PORT` (Railway sets automatically)
- `DB_PATH` (auto-detected as /data)
- `RAILWAY_ENVIRONMENT` (auto-set by Railway)

### **Step 3: Configure Database Volume**
In Railway dashboard → Data:
1. Click "Add storage"
2. Mount path: `/data`
3. Size: 1GB (enough for user data)
4. Click "Save"

### **Step 4: Deploy**
Push your changes to trigger automatic deployment:

```bash
# From your local machine
cd C:\Users\HTW1KOR\Documents\my_learning\git_hub\language-learning-

# Commit the fixes
git add .
git commit -m "Fix Railway deployment: 
- Add PORT environment variable support
- Add /data volume for database persistence
- Fix health check with curl
- Add Railway environment detection"

# Push to GitHub (triggers Railway redeploy)
git push origin main
```

### **Step 5: Monitor Deployment**
In Railway dashboard:
1. Go to Deployments tab
2. Watch build progress
3. Check logs for errors
4. When status = "Success" ✅, app is live!

---

## 🔍 What Was Fixed

### **Issue 1: Database Path ✅ FIXED**
**Before:** Tried to write to /app (read-only after startup)
**After:** Writes to /data (writable, persistent volume)

```python
# Now auto-detects Railway and uses correct path
if os.getenv("RAILWAY_ENVIRONMENT"):
    DB_PATH = "/data/users.db"  # Railway volume
else:
    DB_PATH = "./users.db"       # Local development
```

### **Issue 2: Port Handling ✅ FIXED**
**Before:** Hardcoded port 8000
**After:** Respects $PORT environment variable

```bash
# Dockerfile CMD now uses:
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

### **Issue 3: Health Check ✅ FIXED**
**Before:** Used python (not installed in slim image)
**After:** Uses curl (now included in Dockerfile)

```dockerfile
RUN apt-get install -y curl  # Added to Dockerfile

# Health check now works:
HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD curl -f http://localhost:${PORT:-8000}/api/languages || exit 1
```

### **Issue 4: Startup Entry Point ✅ FIXED**
**Before:** No __main__ block
**After:** Proper entry point for Railway

```python
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, log_level="info")
```

---

## 📋 Checklist Before Deploying

- [ ] All changes committed: `git status` shows clean
- [ ] Railway variables set (GROQ_API_KEY, GEMINI_API_KEY)
- [ ] /data storage volume created in Railway
- [ ] Python 3.11 selected (default)
- [ ] GitHub connected to Railway
- [ ] Railway sees your commits

---

## ✅ Testing Locally First

Before deploying to Railway, test locally:

```bash
# 1. Build Docker image
docker build -t lingolol .

# 2. Run with environment variables
docker run -p 8000:8000 \
  -e GROQ_API_KEY=gsk_xxxxx \
  -e GEMINI_API_KEY=AIza_xxxxx \
  -e PORT=8000 \
  -v lingolol_data:/data \
  lingolol

# 3. Test the app
curl http://localhost:8000/api/languages
```

Or use docker-compose:

```bash
# 1. Copy config
cp .env.example .env

# 2. Edit .env with your API keys

# 3. Run
docker-compose up

# 4. Test
curl http://localhost:8000/api/languages
```

---

## 🔗 Once Deployed

Your app will be at:
```
https://your-project-name.up.railway.app
```

**Test these URLs:**
- `https://your-project-name.up.railway.app/` - Main page
- `https://your-project-name.up.railway.app/api/languages` - API test
- `https://your-project-name.up.railway.app/api/lesson/spanish` - Get lesson

---

## 🐛 If Deployment Fails

### **Check Build Logs**
1. Railway dashboard → Your project
2. Click "Build" section
3. Look for errors like:
   - `ModuleNotFoundError` → Missing in requirements.txt
   - `SyntaxError` → Fix in main.py
   - `FileNotFoundError` → Missing .html files

### **Check Deploy Logs**
1. Railway dashboard → Your project
2. Click "Deploy" section
3. Look for errors like:
   - `Connection refused` → App didn't start
   - `Port already in use` → Conflict (shouldn't happen)
   - `Database error` → /data volume not created

### **Common Fixes**

**If you see "Connection refused":**
```bash
# Check health check start-period (increased to 15s)
# Wait longer before Railway deems it failed
```

**If you see "Database locked":**
```bash
# Already fixed by using /data volume
# Remove old deployment and redeploy
```

**If you see "Module not found":**
```bash
# Update requirements.txt locally
pip install -r requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push origin main
```

---

## 🔄 Redeploy After Changes

Anytime you make changes locally:

```bash
git add .
git commit -m "Describe your changes"
git push origin main
```

Railway automatically rebuilds and redeploys! ✨

---

## 📊 Expected Deployment Time

| Step | Time |
|------|------|
| Build Docker image | 2-3 min |
| Install dependencies | 1-2 min |
| Health check startup | 15 sec |
| **Total** | **5-10 min** |

---

## 🎓 Final Checklist

Before you submit to Railway:

```bash
# 1. All files updated locally?
git status
# Should show no changes

# 2. Can you run locally?
docker-compose up
# Should start without errors

# 3. Test locally works?
curl http://localhost:8000/api/languages
# Should return language list

# 4. API keys configured locally?
cat .env | grep GROQ
cat .env | grep GEMINI
# Should show your keys

# 5. Everything committed?
git log --oneline | head -5
# Should show your recent commits
```

---

## ✨ Success!

Once deployed:
1. ✅ App running on Railway
2. ✅ Database persisting in /data volume
3. ✅ Health checks passing
4. ✅ Users can register and learn languages
5. ✅ 54 languages available
6. ✅ AI chat working (with your API keys)

---

## 📞 Still Need Help?

**Share these when asking for help:**
1. Railway deploy logs (copy/paste the error)
2. `docker build` output (if testing locally)
3. Output of: `python check_setup.py`

---

**Your app is now Railway-ready! 🚀**

Commit your changes and push to deploy:

```bash
git add .
git commit -m "Railway deployment fixes"
git push origin main
```

Then watch it deploy in your Railway dashboard! 🎉
