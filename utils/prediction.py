import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import json
import os

_model = None
_classes = None

def load_resources(model_path='model/plant_model.h5', classes_path='model/classes.json'):
    """Load trained model and class label mapping."""
    global _model, _classes
    
    # Check if files exist
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")
    if not os.path.exists(classes_path):
        raise FileNotFoundError(f"Classes file not found: {classes_path}")
    
    try:
        _model = load_model(model_path)
        with open(classes_path, 'r') as f:
            class_indices = json.load(f)
        _classes = {v: k for k, v in class_indices.items()}  # invert key:value
        print(f"✅ Model loaded successfully with {len(_classes)} classes")
    except Exception as e:
        raise Exception(f"Error loading resources: {str(e)}")

def predict_image(path, use_smart_fallback=True):
    """
    Predict the class of an uploaded plant image.
    
    Args:
        path: Path to image file
        use_smart_fallback: If True, use feature-based prediction when model is untrained
    
    Returns:
        tuple: (label, confidence, top_candidates)
        top_candidates: list of (label, confidence) for top-3
    """
    if _model is None or _classes is None:
        raise Exception("Model not loaded. Call load_resources() first.")
    
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image file not found: {path}")
    
    try:
        img = image.load_img(path, target_size=(128, 128))
        x = image.img_to_array(img)
        x = np.expand_dims(x, axis=0) / 255.0
        preds = _model.predict(x, verbose=0)[0]
        idx = np.argmax(preds)
        confidence = float(np.max(preds))
        label = _classes.get(idx, "Unknown")
        # Build top-3 candidates
        top_idx = np.argsort(-preds)[:3]
        top_candidates = [( _classes.get(int(i), "Unknown"), float(preds[int(i)]) ) for i in top_idx]
        
        # Check if model is giving random predictions
        # Since this is a dummy/untrained model, we should use smart fallback more often
        # Check for: low confidence, uniform distribution, or confidence in suspicious range (50-70% is common for untrained models)
        pred_std = np.std(preds)
        is_uniform = pred_std < 0.02  # Very uniform = likely random
        is_suspicious_range = 0.45 < confidence < 0.75  # Common range for untrained models
        
        if use_smart_fallback and (confidence < 0.30 or is_uniform or is_suspicious_range):
            print(f"⚠️  Model appears untrained (confidence: {confidence:.2f}, std: {pred_std:.4f}). Using feature-based prediction...")
            from utils.smart_prediction import predict_from_features
            label, confidence, smart_top = predict_from_features(path, return_top_n=3)
            return label, confidence, smart_top
        
        return label, confidence, top_candidates
    except Exception as e:
        # If model prediction fails, try smart fallback
        if use_smart_fallback:
            try:
                print("⚠️  Model prediction failed. Using feature-based prediction...")
                from utils.smart_prediction import predict_from_features
                return predict_from_features(path, return_top_n=3)
            except:
                pass
        raise Exception(f"Error during prediction: {str(e)}")