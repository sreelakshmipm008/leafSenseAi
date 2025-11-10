from flask import Flask, render_template, request
import os
import uuid
import json
import traceback

# Import helper modules from utils
from utils.prediction import load_resources, predict_image, _model, _classes
from utils.feature_extraction import color_features, shape_features, texture_features
from utils.preprocessing import load_and_preprocess
from utils.plant_names import get_common_name, get_plant_only_name

# Initialize Flask
app = Flask(__name__)

# Upload folder setup
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size


# ---------- Helper Functions ----------

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ---------- Initialize Model & Classes ----------

try:
    load_resources()
    print("✅ LeafSenseAI initialized successfully!")
except Exception as e:
    print(f"⚠️ Warning: Could not load model at startup: {str(e)}")
    print("   Model will be loaded on first prediction request.")


# ---------- Routes ----------

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Check if file is uploaded
        if 'file' not in request.files:
            return render_template('error.html', message="No file uploaded.")
        file = request.files['file']
        if file.filename == '':
            return render_template('error.html', message="No file selected.")
        if not allowed_file(file.filename):
            return render_template(
                'error.html',
                message=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
            )

        # Save file with a unique name
        filename = f"{uuid.uuid4().hex}_{file.filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Ensure model & classes are loaded
        from utils.prediction import _model, _classes
        if _model is None or _classes is None:
            load_resources()

        # Run prediction
        label, confidence, top_candidates = predict_image(filepath)

        # Extract visual features
        img = load_and_preprocess(filepath)
        color_info = color_features(img)
        shape_info = shape_features(img)
        texture_info = texture_features(img)

        # Compute health score
        color_score = (color_info['v_mean'] / 255) * 40
        green_score = shape_info['green_fraction'] * 40
        texture_score = (1 - min(texture_info['texture_std'] / 50, 1)) * 20
        health_score = round(min(color_score + green_score + texture_score, 100), 2)

        # Load recommendations dynamically
        try:
            with open('model/recommendations.json', 'r', encoding='utf-8') as f:
                recommendations = json.load(f)
        except Exception as e:
            print(f"⚠️ Could not load recommendations: {str(e)}")
            recommendations = {}

        suggestion = recommendations.get(
            label,
            "General care: Ensure proper watering, adequate sunlight, and monitor for pests."
        )

        # Get display names
        plant_common_name = get_common_name(label)
        plant_only = get_plant_only_name(label)

        # Render results
        return render_template(
            'result.html',
            plant=label,
            plant_common_name=plant_common_name,
            plant_only=plant_only,
            confidence=round(confidence * 100, 2),
            health_score=health_score,
            suggestion=suggestion,
            img_path=filepath,
            color=color_info,
            shape=shape_info,
            texture=texture_info,
            top_candidates=[
                {
                    'label': cand[0],
                    'common': get_common_name(cand[0]),
                    'confidence': round(float(cand[1]) * 100, 2)
                } for cand in (top_candidates or [])
            ]
        )

    except FileNotFoundError as e:
        return render_template('error.html', message=f"Model or data file not found: {str(e)}")

    except Exception as e:
        error_details = traceback.format_exc()
        print("Prediction error:", error_details)
        return render_template('error.html', message=f"Prediction error: {str(e)}")


# ---------- Run Flask App ----------

if __name__ == '__main__':
    print("\n" + "-" * 50)
    print("#  LeafSenseAI - Plant Disease Detection System")
    print("-" * 50)
    print("Starting Flask server...")
    print("Access the app at: http://127.0.0.1:5000")
    print("-" * 50 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
