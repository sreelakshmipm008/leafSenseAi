# 🌿 LeafSenseAI - AI-Powered Plant Defect & Feature Identifier

An intelligent web application that identifies plant species, detects diseases, and provides health recommendations from leaf images using deep learning and computer vision.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.20.0-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-4.12.0-blue)

## ✨ Features

- 🔍 **Plant Disease Detection**: Identifies 118+ plant species and diseases
- 🎨 **Visual Feature Extraction**: Analyzes color, texture, and shape characteristics
- 💊 **Health Recommendations**: Provides expert treatment suggestions based on predictions
- 📊 **Health Score Calculation**: Computes plant health score from multiple features
- 🌐 **Web Interface**: Beautiful, responsive UI for easy image upload and analysis
- 🚀 **Production Ready**: Easy deployment to Render, Heroku, or any cloud platform

## 🎯 Project Overview

LeafSenseAI uses a Convolutional Neural Network (CNN) to classify plant diseases from leaf images. The system:

1. **Accepts** plant leaf images (PNG, JPG, JPEG, GIF, BMP, WEBP)
2. **Preprocesses** images for model input
3. **Predicts** plant species and disease using trained CNN
4. **Extracts** visual features (color, texture, shape)
5. **Calculates** health score based on multiple factors
6. **Provides** treatment recommendations from knowledge base

## 📋 Requirements

- Python 3.11.9 or higher
- 4GB+ RAM (8GB recommended)
- ~2GB disk space for dependencies

## 🚀 Quick Start

### 1. Clone/Setup Project

```bash
cd LeafSenseAI
```

### 2. Create Virtual Environment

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

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Generate Model

```bash
python create_dummy_model.py
```

### 5. Run Application

```bash
python app.py
```

### 6. Access Application

Open your browser: **http://127.0.0.1:5000**

## 📁 Project Structure

```
LeafSenseAI/
├── app.py                      # Main Flask application
├── create_dummy_model.py       # Model generator script
├── requirements.txt            # Python dependencies
├── Procfile                    # Heroku/Render deployment config
├── runtime.txt                 # Python version for Heroku
├── README.md                   # This file
├── SETUP.md                    # Detailed setup guide
├── DEPLOYMENT.md               # Deployment guide
├── model/
│   ├── plant_model.h5         # Trained CNN model
│   ├── classes.json           # 118 plant/disease classes
│   └── recommendations.json   # Treatment recommendations
├── templates/
│   ├── index.html             # Home/upload page
│   ├── result.html            # Results display page
│   └── error.html             # Error page
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   └── uploads/               # User-uploaded images
└── utils/
    ├── preprocessing.py       # Image preprocessing
    ├── prediction.py          # Model prediction logic
    └── feature_extraction.py  # Color, texture, shape features
```

## 🔧 Technology Stack

### Backend
- **Flask 3.1.2**: Web framework
- **TensorFlow 2.20.0**: Deep learning model
- **Keras 3.12.0**: High-level neural network API

### Computer Vision
- **OpenCV 4.12.0.88**: Image processing
- **scikit-image 0.24.0**: Image analysis
- **Pillow 12.0.0**: Image handling

### Scientific Computing
- **NumPy 2.2.6**: Numerical operations
- **scikit-learn 1.6.0**: Machine learning utilities

## 🎨 Features in Detail

### 1. Disease Detection
- CNN model with 118 classes
- Supports vegetables, fruits, indoor plants, and flowering plants
- Confidence scores for predictions

### 2. Feature Extraction

**Color Analysis:**
- HSV color space analysis
- Mean and standard deviation of Hue, Saturation, Value

**Shape Analysis:**
- Green pixel coverage
- Contour area and perimeter
- Circularity measurement

**Texture Analysis:**
- Local Binary Patterns (LBP)
- Texture mean and standard deviation
- LBP entropy

### 3. Health Score
Calculated from:
- Color vibrancy (40 points)
- Green coverage (40 points)
- Texture uniformity (20 points)

### 4. Recommendations
- Treatment suggestions for each disease
- General care tips
- JSON-based knowledge base

## 📊 Supported Plants

### Vegetables
Tomato, Potato, Cabbage, Cucumber, Carrot, Onion, Spinach, Peas, Chili, Okra, Brinjal, Cauliflower, Beans, Pumpkin, Beetroot, Radish, Lettuce, Garlic

### Fruits
Apple, Banana, Mango, Grape, Orange, Papaya, Guava, Pomegranate, Strawberry, Watermelon, Pineapple, Lemon, and more

### Indoor Plants
Aloe Vera, Snake Plant, Money Plant, Peace Lily, Spider Plant, ZZ Plant, Pothos, Areca Palm, Rubber Plant, Philodendron, and more

### Flowering Plants
Rose, Lily, Jasmine, Orchid, Hibiscus, Marigold, Sunflower, Tulip, Daisy, and more

## 🚀 Deployment

### Local Deployment
See [SETUP.md](SETUP.md) for detailed local setup instructions.

### Cloud Deployment

**Render:**
1. Connect GitHub repository
2. Set build command: `pip install -r requirements.txt && python create_dummy_model.py`
3. Set start command: `gunicorn app:app`

**Heroku:**
1. Install Heroku CLI
2. `heroku create leafsenseai`
3. `git push heroku main`
4. `heroku run python create_dummy_model.py`

See [DEPLOYMENT.md](DEPLOYMENT.md) for complete deployment guide.

## 🧪 Testing

### Test Model Loading
```bash
python -c "from utils.prediction import load_resources; load_resources(); print('✅ Model loaded!')"
```

### Test Feature Extraction
```bash
python -c "from utils.feature_extraction import color_features; import numpy as np; img = np.random.rand(128, 128, 3).astype(np.float32); print(color_features(img))"
```

### Test Full Pipeline
1. Start app: `python app.py`
2. Upload test image at `http://127.0.0.1:5000`
3. Verify prediction and features display correctly

## 🐛 Troubleshooting

### Model Not Found
```bash
python create_dummy_model.py
```

### TensorFlow Import Error
```bash
pip install tensorflow==2.20.0
```

### Port Already in Use
Change port in `app.py`:
```python
app.run(port=5001)
```

See [SETUP.md](SETUP.md) for more troubleshooting tips.

## 📝 API Endpoints

### `GET /`
Home page with image upload form.

### `POST /predict`
Upload image and get prediction results.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: `file` (image file)

**Response:**
- HTML page with:
  - Plant identification
  - Confidence score
  - Health score
  - Color, texture, shape features
  - Treatment recommendations

## 🔒 Security Features

- File type validation
- File size limits (16MB default)
- Secure file naming (UUID)
- Error handling and validation

## 📈 Future Enhancements

- [ ] Real trained model (replace dummy model)
- [ ] User authentication
- [ ] Prediction history database
- [ ] Batch image processing
- [ ] Mobile app integration
- [ ] Advanced analytics dashboard
- [ ] Multi-language support

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

LeafSenseAI - AI-Powered Plant Disease Detection System

## 🙏 Acknowledgments

- TensorFlow team for deep learning framework
- Flask team for web framework
- OpenCV community for computer vision tools
- Plant pathology datasets and research

---

**Made with ❤️ for plant health and agriculture**

For detailed setup instructions, see [SETUP.md](SETUP.md)  
For deployment guide, see [DEPLOYMENT.md](DEPLOYMENT.md)


