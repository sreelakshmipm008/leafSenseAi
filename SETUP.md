# LeafSenseAI - Setup & Environment Guide

Complete guide for setting up LeafSenseAI development environment.

## 🎯 Project Overview

**LeafSenseAI** is an AI-powered plant disease detection system that:
- Identifies plant species and diseases from leaf images
- Extracts visual features (color, texture, shape)
- Provides health recommendations based on predictions

## 📋 System Requirements

- **OS**: Windows 10/11, Linux, or macOS
- **Python**: 3.11.9 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: ~2GB for dependencies

## 🔧 Step-by-Step Setup

### Step 1: Verify Python Installation

```bash
python --version
```

Should output: `Python 3.11.9` or higher

If Python is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **Linux**: `sudo apt-get install python3.11`
- **Mac**: `brew install python@3.11`

### Step 2: Navigate to Project Directory

```bash
cd C:\Users\sreel\Desktop\MCA\LeafSenseAI
```

### Step 3: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv my-venv
.\my-venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv my-venv
my-venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv my-venv
source my-venv/bin/activate
```

You should see `(my-venv)` in your terminal prompt.

### Step 4: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.1.2 (Web framework)
- TensorFlow 2.20.0 (Deep learning)
- OpenCV 4.12.0.88 (Computer vision)
- NumPy 2.2.6 (Scientific computing)
- scikit-image 0.24.0 (Image processing)
- And other dependencies...

**Installation time**: ~5-10 minutes depending on internet speed

### Step 6: Generate Dummy Model

```bash
python create_dummy_model.py
```

Expected output:
```
✅ Found 118 classes in classes.json
✅ Dummy model created and saved at: model/plant_model.h5
   Model architecture: Input (128x128x3) -> 118 classes
```

### Step 7: Verify Installation

Test imports:
```bash
python -c "import tensorflow as tf; import cv2; import flask; print('✅ All imports successful!')"
```

### Step 8: Run the Application

```bash
python app.py
```

You should see:
```
==================================================
🌿 LeafSenseAI - Plant Disease Detection System
==================================================
Starting Flask server...
Access the app at: http://127.0.0.1:5000
==================================================
```

### Step 9: Access the Application

Open your browser and navigate to:
**http://127.0.0.1:5000**

---

## 🔍 Verification Checklist

- [ ] Python 3.11+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip list` shows all packages)
- [ ] Model file exists (`model/plant_model.h5`)
- [ ] Classes JSON exists (`model/classes.json`)
- [ ] Recommendations JSON exists (`model/recommendations.json`)
- [ ] Flask app starts without errors
- [ ] Can access `http://127.0.0.1:5000` in browser

---

## 🐛 Common Setup Issues

### Issue 1: "ModuleNotFoundError: No module named 'tensorflow'"

**Cause**: Virtual environment not activated or dependencies not installed.

**Solution**:
```bash
# Activate venv first
.\my-venv\Scripts\Activate.ps1  # Windows
# or
source my-venv/bin/activate  # Linux/Mac

# Then install
pip install -r requirements.txt
```

### Issue 2: "TensorFlow not compatible with Python 3.11"

**Cause**: TensorFlow 2.20.0 is compatible with Python 3.11. If you see this error, check Python version.

**Solution**:
```bash
python --version  # Should be 3.11.x
pip install tensorflow==2.20.0
```

### Issue 3: "Could not load image from..."

**Cause**: Image file path issue or unsupported format.

**Solution**: 
- Ensure image is in supported format (PNG, JPG, JPEG, GIF, BMP, WEBP)
- Check file path is correct
- Verify file permissions

### Issue 4: "Model file not found"

**Cause**: Model not generated yet.

**Solution**:
```bash
python create_dummy_model.py
```

### Issue 5: PowerShell Execution Policy Error

**Cause**: PowerShell script execution is restricted.

**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue 6: Port 5000 Already in Use

**Cause**: Another application is using port 5000.

**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

---

## 📦 Dependency Details

### Core Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.1.2 | Web framework |
| TensorFlow | 2.20.0 | Deep learning model |
| OpenCV | 4.12.0.88 | Image processing |
| NumPy | 2.2.6 | Numerical computing |
| scikit-image | 0.24.0 | Image analysis |
| Pillow | 12.0.0 | Image handling |
| scikit-learn | 1.6.0 | ML utilities |

### Optional Dependencies

- `matplotlib`: For visualization (development)
- `pandas`: For data analysis (if needed)

---

## 🔄 Updating Dependencies

To update all packages:
```bash
pip install --upgrade -r requirements.txt
```

To update a specific package:
```bash
pip install --upgrade tensorflow
```

---

## 🧪 Testing the Setup

### Test 1: Import Test
```python
python -c "from utils.prediction import load_resources; load_resources(); print('✅ Model loaded!')"
```

### Test 2: Feature Extraction Test
```python
python -c "from utils.feature_extraction import color_features, shape_features; import numpy as np; img = np.random.rand(128, 128, 3); print('✅ Features:', color_features(img))"
```

### Test 3: Full Pipeline Test
1. Start the app: `python app.py`
2. Open browser: `http://127.0.0.1:5000`
3. Upload a test image
4. Verify prediction works

---

## 📁 Project Structure

```
LeafSenseAI/
├── app.py                      # Main Flask application
├── create_dummy_model.py       # Model generator script
├── requirements.txt            # Python dependencies
├── SETUP.md                    # This file
├── DEPLOYMENT.md               # Deployment guide
├── model/
│   ├── plant_model.h5         # Trained model (generated)
│   ├── classes.json           # Class labels mapping
│   └── recommendations.json   # Treatment recommendations
├── templates/
│   ├── index.html             # Home page
│   ├── result.html            # Results page
│   └── error.html             # Error page
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   └── uploads/               # Uploaded images (auto-created)
└── utils/
    ├── __init__.py
    ├── preprocessing.py       # Image preprocessing
    ├── prediction.py          # Model prediction
    └── feature_extraction.py  # Feature extraction
```

---

## 🎓 VS Code Setup (Optional)

### Recommended Extensions

1. **Python** (Microsoft)
2. **Pylance** (Microsoft)
3. **Python Docstring Generator**

### VS Code Settings

Create `.vscode/settings.json`:
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/my-venv/Scripts/python.exe",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false,
    "python.linting.flake8Enabled": true
}
```

---

## ✅ Next Steps

After setup is complete:

1. ✅ Test the application with sample images
2. ✅ Review the code structure
3. ✅ Customize recommendations in `model/recommendations.json`
4. ✅ Train a real model (optional, replace dummy model)
5. ✅ Deploy to cloud (see DEPLOYMENT.md)

---

## 🆘 Getting Help

If you encounter issues:

1. Check this guide's troubleshooting section
2. Verify all dependencies are installed: `pip list`
3. Check Python version: `python --version`
4. Review error messages carefully
5. Ensure virtual environment is activated

---

**Setup Complete! You're ready to use LeafSenseAI! 🌿**


