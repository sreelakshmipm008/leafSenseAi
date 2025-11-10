"""
Utility to get common names for plants
"""
import json
import os

_common_names = None

def load_common_names():
    """Load common names mapping."""
    global _common_names
    if _common_names is None:
        path = 'model/plant_common_names.json'
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                _common_names = json.load(f)
        else:
            _common_names = {}
    return _common_names

def get_common_name(plant_key):
    """
    Get common name for a plant.
    
    Args:
        plant_key: Plant key like "Tomato___Leaf_Mold"
    
    Returns:
        Common name string or formatted plant name
    """
    if _common_names is None:
        load_common_names()
    
    # Extract plant name (before ___)
    plant_name = plant_key.split('___')[0] if '___' in plant_key else plant_key
    
    # Try to get common name
    if plant_name in _common_names:
        common = _common_names[plant_name]
    else:
        # Fallback: format the name nicely
        common = plant_name.replace('_', ' ').title()
    
    # Extract disease (after ___)
    if '___' in plant_key:
        disease = plant_key.split('___')[1].replace('_', ' ')
        return f"{common} - {disease}"
    
    return common

def get_plant_only_name(plant_key):
    """Get just the plant name without disease."""
    plant_name = plant_key.split('___')[0] if '___' in plant_key else plant_key
    
    if _common_names is None:
        load_common_names()
    
    if plant_name in _common_names:
        return _common_names[plant_name]
    else:
        return plant_name.replace('_', ' ').title()


