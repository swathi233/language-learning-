#!/usr/bin/env python3
"""
LingoLOL Health Check & Troubleshooting Tool
Run this to diagnose common setup issues.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.9+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ Python 3.9+ required, you have", f"{version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}")
    return True

def check_dependencies():
    """Check if all required packages are installed"""
    required = ["fastapi", "uvicorn", "httpx", "pydantic"]
    missing = []
    
    for pkg in required:
        try:
            __import__(pkg)
            print(f"✅ {pkg}")
        except ImportError:
            print(f"❌ {pkg} - not installed")
            missing.append(pkg)
    
    if missing:
        print(f"\n💡 Fix: pip install {' '.join(missing)}")
        return False
    return True

def check_env_file():
    """Check if .env file exists and has API keys"""
    env_path = Path(".env")
    
    if not env_path.exists():
        print("❌ .env file not found")
        print("💡 Fix: Copy .env.example to .env and add your API keys")
        return False
    
    print("✅ .env file exists")
    
    # Check for API keys
    with open(env_path) as f:
        content = f.read()
    
    has_groq = "GROQ_API_KEY" in content and "your_" not in content.split("GROQ_API_KEY=")[1].split("\n")[0]
    has_gemini = "GEMINI_API_KEY" in content and "your_" not in content.split("GEMINI_API_KEY=")[1].split("\n")[0]
    
    if has_groq:
        print("✅ GROQ_API_KEY configured")
    else:
        print("⚠️  GROQ_API_KEY not configured")
    
    if has_gemini:
        print("✅ GEMINI_API_KEY configured")
    else:
        print("⚠️  GEMINI_API_KEY not configured")
    
    if not (has_groq or has_gemini):
        print("❌ No LLM keys configured!")
        print("💡 Get a free API key:")
        print("   - Groq: https://console.groq.com")
        print("   - Gemini: https://ai.google.dev")
        return False
    
    return True

def check_files():
    """Check if key files exist"""
    files = ["main.py", "lessons.py", "ui.html"]
    all_exist = True
    
    for file in files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - missing!")
            all_exist = False
    
    return all_exist

def test_imports():
    """Test if the app can import successfully"""
    try:
        import main
        print("✅ main.py imports successfully")
        return True
    except Exception as e:
        print(f"❌ Error importing main.py: {e}")
        return False

def test_database():
    """Test database initialization"""
    db_path = Path(os.getenv("DB_PATH", "users.db"))
    
    try:
        import sqlite3
        con = sqlite3.connect(str(db_path))
        con.execute("CREATE TABLE IF NOT EXISTS test(id INTEGER PRIMARY KEY)")
        con.close()
        print(f"✅ Database works ({db_path})")
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def main():
    print("🔍 LingoLOL Health Check\n")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Configuration (.env)", check_env_file),
        ("Project Files", check_files),
        ("App Imports", test_imports),
        ("Database", test_database),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n{name}:")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"❌ Check failed: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    if all(results):
        print("✅ All checks passed! Run: uvicorn main:app --reload")
    else:
        print("❌ Some checks failed. See above for fixes.")
        sys.exit(1)

if __name__ == "__main__":
    main()
