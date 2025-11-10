import cv2
import numpy as np

def load_and_preprocess(path, target_size=(128, 128)):
    """Load and preprocess image for feature extraction."""
    try:
        img = cv2.imread(path)
        if img is None:
            raise ValueError(f"Could not load image from {path}")
        
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, target_size)
        img = img / 255.0
        return img.astype(np.float32)
    except Exception as e:
        raise Exception(f"Error in image preprocessing: {str(e)}")