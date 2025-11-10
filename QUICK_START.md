# 🚀 Quick Start Guide - LeafSenseAI

Get up and running in 5 minutes!

## ⚡ Fast Setup

### 1. Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\my-venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
my-venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source my-venv/bin/activate
```

### 2. Install Dependencies (if not already done)

```bash
pip install -r requirements.txt
```

### 3. Generate Model (if not already done)

```bash
python create_dummy_model.py
```

### 4. Run the App

```bash
python app.py
```

### 5. Open Browser

Navigate to: **http://127.0.0.1:5000**

## ✅ Verify Everything Works

### Test 1: Check Model
```bash
python -c "from utils.prediction import load_resources; load_resources(); print('✅ Model OK')"
```

### Test 2: Check Features
```bash
python -c "from utils.feature_extraction import color_features; print('✅ Features OK')"
```

### Test 3: Run App
```bash
python app.py
```
Then upload a test image at http://127.0.0.1:5000

## 🐛 Quick Fixes

**Problem**: Module not found
**Fix**: `pip install -r requirements.txt`

**Problem**: Model not found
**Fix**: `python create_dummy_model.py`

**Problem**: Port in use
**Fix**: Change port in `app.py` to 5001

## 📚 Need More Help?

- **Detailed Setup**: See [SETUP.md](SETUP.md)
- **Deployment**: See [DEPLOYMENT.md](DEPLOYMENT.md)
- **Full Documentation**: See [README.md](README.md)

---

**You're all set! 🌿**


