# LeafSenseAI - Deployment Guide

This guide covers deploying LeafSenseAI locally and on cloud platforms (Render, Heroku).

## 📋 Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git (for version control)

## 🚀 Local Deployment

### Step 1: Clone/Setup Project

```bash
cd LeafSenseAI
```

### Step 2: Create Virtual Environment

**Windows:**
```powershell
python -m venv my-venv
.\my-venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv my-venv
source my-venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Generate Dummy Model (if not already created)

```bash
python create_dummy_model.py
```

This creates `model/plant_model.h5` with 118 classes matching your `classes.json`.

### Step 5: Run the Application

```bash
python app.py
```

The app will be available at: **http://127.0.0.1:5000**

### Step 6: Test the Application

1. Open your browser and navigate to `http://127.0.0.1:5000`
2. Upload a plant leaf image (PNG, JPG, JPEG, GIF, BMP, or WEBP)
3. View the prediction results with health analysis

---

## ☁️ Cloud Deployment

### Option 1: Render Deployment

#### Step 1: Prepare for Render

1. **Create `render.yaml`** (optional, for Render Blueprint):
```yaml
services:
  - type: web
    name: leafsenseai
    env: python
    buildCommand: pip install -r requirements.txt && python create_dummy_model.py
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

2. **Create `Procfile`**:
```
web: gunicorn app:app
```

3. **Update `requirements.txt`** to include gunicorn:
```
gunicorn==21.2.0
```

#### Step 2: Deploy on Render

1. Sign up at [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: leafsenseai
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt && python create_dummy_model.py`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Add environment variables (if needed)
6. Click "Create Web Service"

#### Step 3: Configure Render Settings

- **Auto-Deploy**: Enable if you want automatic deployments on git push
- **Health Check Path**: `/`
- **Instance Type**: Free tier is sufficient for testing

---

### Option 2: Heroku Deployment

#### Step 1: Install Heroku CLI

Download from [heroku.com/cli](https://devcenter.heroku.com/articles/heroku-cli)

#### Step 2: Create Heroku App

```bash
heroku login
heroku create leafsenseai
```

#### Step 3: Create Required Files

1. **`Procfile`**:
```
web: gunicorn app:app
```

2. **`runtime.txt`**:
```
python-3.11.9
```

3. **Update `requirements.txt`** to include:
```
gunicorn==21.2.0
```

#### Step 4: Deploy

```bash
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

#### Step 5: Generate Model on Heroku

```bash
heroku run python create_dummy_model.py
```

Or add it to the build process in `Procfile`:
```
release: python create_dummy_model.py
web: gunicorn app:app
```

---

## 🔧 Configuration for Production

### Environment Variables

Create a `.env` file (for local) or set in cloud platform:

```env
FLASK_ENV=production
FLASK_DEBUG=False
PORT=5000
```

### Update `app.py` for Production

```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

---

## 📦 File Structure for Deployment

Ensure these files are present:

```
LeafSenseAI/
├── app.py
├── requirements.txt
├── Procfile (for Heroku/Render)
├── runtime.txt (for Heroku)
├── create_dummy_model.py
├── model/
│   ├── classes.json
│   ├── recommendations.json
│   └── plant_model.h5 (generated)
├── templates/
│   ├── index.html
│   ├── result.html
│   └── error.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── uploads/ (created automatically)
└── utils/
    ├── __init__.py
    ├── preprocessing.py
    ├── prediction.py
    └── feature_extraction.py
```

---

## 🐛 Troubleshooting

### Issue: Model not found
**Solution**: Run `python create_dummy_model.py` before starting the app.

### Issue: TensorFlow import error
**Solution**: Ensure Python 3.11 and TensorFlow 2.20.0 are installed:
```bash
pip install tensorflow==2.20.0
```

### Issue: Port already in use
**Solution**: Change port in `app.py`:
```python
app.run(port=5001)  # Use different port
```

### Issue: Memory errors on cloud
**Solution**: 
- Use a smaller model or reduce image size
- Upgrade to a higher tier instance
- Optimize model loading (lazy loading)

### Issue: File upload size limit
**Solution**: Adjust in `app.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024  # 32MB
```

---

## 📊 Monitoring & Logs

### Render
- View logs in Render dashboard → Logs tab
- Set up alerts for errors

### Heroku
```bash
heroku logs --tail
heroku logs --tail --app leafsenseai
```

---

## 🔒 Security Considerations

1. **File Upload Validation**: Already implemented in `app.py`
2. **Rate Limiting**: Consider adding Flask-Limiter for production
3. **HTTPS**: Always use HTTPS in production (Render/Heroku provide this)
4. **Environment Variables**: Never commit secrets to Git

---

## 📈 Performance Optimization

1. **Model Caching**: Model is loaded once at startup (already implemented)
2. **Image Caching**: Consider caching preprocessed images
3. **CDN**: Use CDN for static files in production
4. **Database**: Consider adding SQLite/PostgreSQL for prediction history

---

## ✅ Deployment Checklist

- [ ] All dependencies in `requirements.txt`
- [ ] Model file generated (`model/plant_model.h5`)
- [ ] `Procfile` created (for Heroku/Render)
- [ ] Environment variables set (if needed)
- [ ] Static files accessible
- [ ] Error handling tested
- [ ] File upload tested
- [ ] Prediction pipeline tested
- [ ] Logs monitored

---

## 🆘 Support

For issues or questions:
1. Check the troubleshooting section
2. Review application logs
3. Verify all dependencies are installed
4. Ensure Python version is 3.11+

---

**Happy Deploying! 🌿**


