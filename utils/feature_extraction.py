import cv2
import numpy as np
from skimage import feature

def color_features(img):
    """Extract color features from plant image."""
    try:
        # Convert back to uint8 for OpenCV operations
        img_uint8 = (img * 255).astype('uint8')
        hsv = cv2.cvtColor(img_uint8, cv2.COLOR_RGB2HSV)
        
        h_mean = hsv[:, :, 0].mean()
        s_mean = hsv[:, :, 1].mean()
        v_mean = hsv[:, :, 2].mean()
        
        # Additional color statistics
        h_std = hsv[:, :, 0].std()
        s_std = hsv[:, :, 1].std()
        v_std = hsv[:, :, 2].std()
        
        return {
            'h_mean': float(h_mean), 
            's_mean': float(s_mean), 
            'v_mean': float(v_mean),
            'h_std': float(h_std),
            's_std': float(s_std),
            'v_std': float(v_std)
        }
    except Exception as e:
        raise Exception(f"Error extracting color features: {str(e)}")

def shape_features(img):
    """Extract shape features from plant image."""
    try:
        img_uint8 = (img * 255).astype('uint8')
        hsv = cv2.cvtColor(img_uint8, cv2.COLOR_RGB2HSV)
        
        # Define green color range in HSV
        lower_green = np.array([25, 40, 40])
        upper_green = np.array([95, 255, 255])
        
        mask = cv2.inRange(hsv, lower_green, upper_green)
        green_pixels = np.sum(mask > 0)
        total_pixels = img.shape[0] * img.shape[1]
        green_ratio = green_pixels / total_pixels if total_pixels > 0 else 0
        
        # Calculate contour features
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            perimeter = cv2.arcLength(largest_contour, True)
            circularity = (4 * np.pi * area) / (perimeter ** 2) if perimeter > 0 else 0
        else:
            area = 0
            perimeter = 0
            circularity = 0
        
        return {
            'green_fraction': round(green_ratio, 3),
            'contour_area': float(area),
            'perimeter': float(perimeter),
            'circularity': round(circularity, 3)
        }
    except Exception as e:
        raise Exception(f"Error extracting shape features: {str(e)}")

def texture_features(img):
    """Extract texture features using Local Binary Patterns (LBP)."""
    try:
        img_uint8 = (img * 255).astype('uint8')
        gray = cv2.cvtColor(img_uint8, cv2.COLOR_RGB2GRAY)
        
        # Local Binary Pattern
        radius = 3
        n_points = 8 * radius
        lbp = feature.local_binary_pattern(gray, n_points, radius, method='uniform')
        lbp_hist, _ = np.histogram(lbp.ravel(), bins=n_points + 2, range=(0, n_points + 2))
        lbp_hist = lbp_hist.astype(float)
        lbp_hist /= (lbp_hist.sum() + 1e-7)  # Normalize
        
        # Calculate texture statistics
        texture_mean = float(np.mean(lbp))
        texture_std = float(np.std(lbp))
        
        return {
            'texture_mean': texture_mean,
            'texture_std': texture_std,
            'lbp_entropy': float(-np.sum(lbp_hist * np.log(lbp_hist + 1e-7)))
        }
    except Exception as e:
        raise Exception(f"Error extracting texture features: {str(e)}")