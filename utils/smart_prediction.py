"""
Smart prediction using image features when model is untrained
This provides better predictions than random dummy model
"""
import cv2
import numpy as np
from utils.preprocessing import load_and_preprocess
from utils.feature_extraction import color_features, shape_features, texture_features
import json
import os

def predict_from_features(image_path, classes_path='model/classes.json', return_top_n=3):
    """
    Predict plant type based on image features when model is untrained.
    This uses heuristics based on color, texture, and shape.
    
    Args:
        image_path: Path to image file
        classes_path: Path to classes.json
        return_top_n: Return top N predictions (default: just best)
    
    Returns:
        tuple: (label, confidence, top_candidates)
        top_candidates: list of (label, confidence) for top-N
    """
    # Load classes
    with open(classes_path, 'r') as f:
        classes = json.load(f)
    
    # Extract features
    img = load_and_preprocess(image_path)
    color = color_features(img)
    shape = shape_features(img)
    texture = texture_features(img)
    
    # Scoring system for different plant types
    scores = {}
    
    # Analyze features
    green_ratio = shape['green_fraction']
    hue = color['h_mean']
    saturation = color['s_mean']
    brightness = color['v_mean']
    texture_var = texture['texture_std']
    h_std = color.get('h_std', 0)  # Hue variation
    
    # Rule 1: Leafy vegetables (high green, high saturation)
    if green_ratio > 0.6 and saturation > 80:
        if 40 <= hue <= 75:  # Green hue range
            if green_ratio > 0.75:
                # Very leafy
                for plant in ['Spinach', 'Lettuce', 'Cabbage', 'Kale', 'Basil', 'Mint', 'Parsley']:
                    for key in classes.keys():
                        if plant.lower() in key.lower() and 'healthy' not in key.lower():
                            scores[key] = scores.get(key, 0) + 3
    
    # Rule 2: Fruiting vegetables (medium green, round shapes)
    if 0.3 < green_ratio < 0.7 and saturation > 60:
        if shape['circularity'] > 0.5:
            for plant in ['Tomato', 'Pepper', 'Bell_Pepper', 'Chili', 'Okra']:
                for key in classes.keys():
                    if plant.lower() in key.lower():
                        scores[key] = scores.get(key, 0) + 2
    
    # Rule 3: Root vegetables (low green, darker)
    if green_ratio < 0.3 and brightness < 120:
        for plant in ['Potato', 'Carrot', 'Onion', 'Garlic', 'Ginger', 'Radish', 'Beetroot']:
            for key in classes.keys():
                if plant.lower() in key.lower():
                    scores[key] = scores.get(key, 0) + 2
    
    # Rule 4: Fruits (various colors, medium-high brightness)
    if brightness > 100 and saturation > 50:
        if hue < 20 or hue > 160:  # Red/Yellow range
            for plant in ['Apple', 'Cherry', 'Strawberry', 'Tomato']:
                for key in classes.keys():
                    if plant.lower() in key.lower() and 'healthy' in key.lower():
                        scores[key] = scores.get(key, 0) + 3
        elif 20 <= hue <= 40:  # Orange/Yellow range
            for plant in ['Orange', 'Lemon', 'Mango', 'Papaya', 'Banana']:
                for key in classes.keys():
                    if plant.lower() in key.lower():
                        scores[key] = scores.get(key, 0) + 2
    
    # Rule 5: Flowering plants (high saturation, various colors)
    if saturation > 100 and brightness > 120:
        if texture_var > 15:  # Complex texture
            for plant in ['Rose', 'Hibiscus', 'Marigold', 'Sunflower', 'Daisy', 'Tulip']:
                for key in classes.keys():
                    if plant.lower() in key.lower():
                        scores[key] = scores.get(key, 0) + 2
    
    # Rule 6: Aloe Vera specific detection (PRIORITY)
    # Aloe characteristics:
    # - Medium-high green coverage (0.3-0.85)
    # - Green-yellow hue (50-85) - Aloe has distinctive green-yellow tint
    # - Moderate-high saturation (50-140)
    # - Lower texture variation (smooth, fleshy, succulent leaves)
    # - Lower hue variation (more uniform color, no stripes)
    # - Thick, fleshy appearance (moderate brightness)
    aloe_score = 0
    
    # Broader range for Aloe detection
    if 0.3 < green_ratio < 0.85:  # Can have varying green coverage
        if 50 <= hue <= 85:  # Green-yellow range (Aloe's distinctive color)
            if 50 < saturation < 140:  # Moderate to high saturation
                if texture_var < 35:  # Smoother texture (fleshy leaves)
                    if h_std < 30:  # More uniform color (no stripes)
                        # Strong Aloe indicators
                        if 100 < brightness < 180:  # Moderate brightness (not too dark)
                            aloe_score = 10  # Very strong Aloe indicator
                        else:
                            aloe_score = 7
                    elif h_std < 40:
                        aloe_score = 5
                elif texture_var < 45 and h_std < 25:
                    aloe_score = 4  # Still could be Aloe
    
    # Apply Aloe scores
    if aloe_score > 0:
        for key in classes.keys():
            if 'aloe' in key.lower():
                scores[key] = scores.get(key, 0) + aloe_score
                # Boost Aloe even more if it matches well
                if aloe_score >= 7:
                    scores[key] = scores.get(key, 0) + 2  # Extra boost
            elif 'snake_plant' in key.lower() or 'snake' in key.lower():
                scores[key] = scores.get(key, 0) - 3  # Strong penalty for Snake Plant
            elif 'peace_lily' in key.lower() or 'peace' in key.lower():
                scores[key] = scores.get(key, 0) - 2  # Penalize Peace Lily (different leaf structure)
    
    # Rule 6b: Snake Plant specific detection
    # Snake Plant characteristics:
    # - Darker green (hue 60-95)
    # - Higher texture variation (vertical stripes/patterns)
    # - More variation in hue (striped pattern)
    snake_score = 0
    if 0.3 < green_ratio < 0.75:
        if 60 <= hue <= 95:  # Darker green
            if texture_var > 18:  # More texture (stripes)
                if h_std > 15:  # More color variation (stripes)
                    snake_score = 7  # Strong Snake Plant indicator
                else:
                    snake_score = 4
            elif texture_var > 12:
                snake_score = 2
    
    if snake_score > 0:
        for key in classes.keys():
            if 'snake_plant' in key.lower() or 'snake' in key.lower():
                scores[key] = scores.get(key, 0) + snake_score
            elif 'aloe' in key.lower():
                scores[key] = scores.get(key, 0) - 2  # Penalize Aloe for Snake Plant images
    
    # Rule 6c: Other indoor plants (moderate green, lower texture variation)
    if 0.4 < green_ratio < 0.8 and texture_var < 20:
        for plant in ['Peace_Lily', 'Spider_Plant', 'Pothos', 'Philodendron', 'ZZ_Plant']:
            for key in classes.keys():
                if plant.lower() in key.lower() and 'aloe' not in key.lower() and 'snake' not in key.lower():
                    scores[key] = scores.get(key, 0) + 1
    
    # Rule 7: Disease indicators (high texture variation, color spots)
    if texture_var > 25 or (saturation < 50 and brightness < 100):
        # Likely diseased - look for disease classes
        for key in classes.keys():
            if any(disease in key.lower() for disease in ['spot', 'blight', 'rot', 'mildew', 'rust']):
                scores[key] = scores.get(key, 0) + 1
    
    # Find best match
    if scores:
        # Sort by score
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        best_match = sorted_scores[0]
        best_score = best_match[1]
        
        # Calculate confidence based on score and margin
        if len(sorted_scores) > 1:
            margin = best_score - sorted_scores[1][1]  # Difference from second best
            confidence = min(0.75, 0.55 + (best_score * 0.02) + (margin * 0.1))
        else:
            confidence = min(0.70, 0.55 + (best_score * 0.02))
        
        # Build top-N list
        top_n = [(k, min(0.75, 0.55 + (v * 0.02))) for k, v in sorted_scores[:return_top_n]]
        # Debug output
        print(f"🔍 Feature analysis:")
        print(f"   Green ratio: {green_ratio:.2f}, Hue: {hue:.1f}, Saturation: {saturation:.1f}")
        print(f"   Texture std: {texture_var:.2f}, Hue std: {h_std:.1f}")
        print(f"   Top predictions: {sorted_scores[:3]}")
        
        return best_match[0], confidence, top_n
    
    # Fallback: Return most common plants
    common_fallbacks = [
        'Tomato___Leaf_Mold',
        'Apple___Black_rot',
        'Potato___Late_blight',
        'Rose___Black_spot',
        'Cabbage___Black_rot'
    ]
    
    for fallback in common_fallbacks:
        if fallback in classes:
            # Return with simple top list including fallback
            return fallback, 0.55, [(fallback, 0.55)]
    
    # Ultimate fallback
    first_class = list(classes.keys())[0]
    return first_class, 0.50, [(first_class, 0.50)]

