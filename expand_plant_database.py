"""
Script to expand plant database with more plants and add common names
"""
import json
import os

# Read existing data
with open('model/classes.json', 'r') as f:
    classes = json.load(f)

with open('model/recommendations.json', 'r') as f:
    recommendations = json.load(f)

# New plants to add (starting from index 120)
new_plants = [
    # More Vegetables
    ("Corn___Rust", "Corn / Maize - Rust disease"),
    ("Corn___Leaf_blight", "Corn / Maize - Leaf blight"),
    ("Broccoli___Downy_mildew", "Broccoli - Downy mildew"),
    ("Bell_Pepper___Anthracnose", "Bell Pepper / Capsicum - Anthracnose"),
    ("Zucchini___Powdery_mildew", "Zucchini / Courgette - Powdery mildew"),
    ("Squash___Bacterial_wilt", "Squash - Bacterial wilt"),
    ("Sweet_Potato___Leaf_spot", "Sweet Potato - Leaf spot"),
    ("Turnip___White_rust", "Turnip - White rust"),
    ("Kale___Downy_mildew", "Kale - Downy mildew"),
    ("Celery___Leaf_spot", "Celery - Leaf spot"),
    ("Asparagus___Rust", "Asparagus - Rust"),
    ("Artichoke___Powdery_mildew", "Artichoke - Powdery mildew"),
    ("Brussels_Sprouts___Black_rot", "Brussels Sprouts - Black rot"),
    
    # More Fruits
    ("Avocado___Anthracnose", "Avocado - Anthracnose"),
    ("Kiwi___Bacterial_canker", "Kiwi - Bacterial canker"),
    ("Blueberry___Leaf_spot", "Blueberry - Leaf spot"),
    ("Raspberry___Rust", "Raspberry - Rust"),
    ("Blackberry___Anthracnose", "Blackberry - Anthracnose"),
    ("Cranberry___Fruit_rot", "Cranberry - Fruit rot"),
    ("Peach___Leaf_curl", "Peach - Leaf curl"),
    ("Apricot___Brown_rot", "Apricot - Brown rot"),
    ("Fig___Rust", "Fig - Rust"),
    ("Date___Bayoud", "Date Palm - Bayoud disease"),
    ("Olive___Peacock_spot", "Olive - Peacock spot"),
    
    # Nuts
    ("Almond___Leaf_spot", "Almond - Leaf spot"),
    ("Walnut___Blight", "Walnut - Blight"),
    ("Pistachio___Alternaria", "Pistachio - Alternaria"),
    ("Hazelnut___Bacterial_blight", "Hazelnut - Bacterial blight"),
    ("Peanut___Leaf_spot", "Peanut / Groundnut - Leaf spot"),
    
    # Grains & Legumes
    ("Wheat___Rust", "Wheat - Rust"),
    ("Rice___Blast", "Rice - Blast disease"),
    ("Soybean___Rust", "Soybean - Rust"),
    ("Lentil___Ascochyta", "Lentil - Ascochyta blight"),
    ("Chickpea___Fusarium", "Chickpea / Garbanzo - Fusarium wilt"),
    ("Black_Gram___Yellow_mosaic", "Black Gram / Urad Dal - Yellow mosaic"),
    ("Green_Gram___Powdery_mildew", "Green Gram / Moong Dal - Powdery mildew"),
    
    # Spices & Herbs
    ("Fenugreek___Powdery_mildew", "Fenugreek / Methi - Powdery mildew"),
    ("Coriander___Leaf_spot", "Coriander / Cilantro - Leaf spot"),
    ("Parsley___Leaf_blight", "Parsley - Leaf blight"),
    ("Oregano___Root_rot", "Oregano - Root rot"),
    ("Thyme___Rust", "Thyme - Rust"),
    ("Sage___Powdery_mildew", "Sage - Powdery mildew"),
    ("Dill___Downy_mildew", "Dill - Downy mildew"),
    ("Fennel___Rust", "Fennel - Rust"),
    ("Cumin___Blight", "Cumin - Blight"),
    ("Mustard___White_rust", "Mustard - White rust"),
    ("Black_Pepper___Foot_rot", "Black Pepper - Foot rot"),
    ("Cardamom___Leaf_spot", "Cardamom - Leaf spot"),
    ("Turmeric___Leaf_spot", "Turmeric - Leaf spot"),
    ("Ginger___Soft_rot", "Ginger - Soft rot"),
    ("Cinnamon___Leaf_blight", "Cinnamon - Leaf blight"),
    
    # More Indoor Plants
    ("Monstera___Leaf_spot", "Monstera / Swiss Cheese Plant - Leaf spot"),
    ("Fiddle_Leaf_Fig___Leaf_drop", "Fiddle Leaf Fig - Leaf drop"),
    ("Bird_of_Paradise___Leaf_split", "Bird of Paradise - Leaf split"),
    ("String_of_Pearls___Root_rot", "String of Pearls - Root rot"),
    ("Pothos_Golden___Yellowing", "Golden Pothos - Yellowing"),
    ("Monstera_Deliciosa___Browning", "Monstera Deliciosa - Browning"),
    ("Ficus___Leaf_drop", "Ficus / Weeping Fig - Leaf drop"),
    ("Schefflera___Leaf_spot", "Schefflera / Umbrella Tree - Leaf spot"),
    ("Dieffenbachia___Leaf_yellowing", "Dieffenbachia / Dumb Cane - Leaf yellowing"),
    ("Aglaonema___Brown_tips", "Aglaonema / Chinese Evergreen - Brown tips"),
    
    # More Flowering Plants
    ("Azalea___Leaf_spot", "Azalea - Leaf spot"),
    ("Camellia___Flower_blight", "Camellia - Flower blight"),
    ("Magnolia___Leaf_spot", "Magnolia - Leaf spot"),
    ("Wisteria___Powdery_mildew", "Wisteria - Powdery mildew"),
    ("Hydrangea___Leaf_spot", "Hydrangea - Leaf spot"),
    ("Peony___Botrytis", "Peony - Botrytis blight"),
    ("Iris___Leaf_spot", "Iris - Leaf spot"),
    ("Gladiolus___Fusarium", "Gladiolus - Fusarium rot"),
    ("Aster___Powdery_mildew", "Aster - Powdery mildew"),
    ("Snapdragon___Rust", "Snapdragon - Rust"),
    ("Impatiens___Downy_mildew", "Impatiens - Downy mildew"),
    ("Vinca___Leaf_spot", "Vinca / Periwinkle - Leaf spot"),
    
    # More Trees
    ("Oak___Anthracnose", "Oak - Anthracnose"),
    ("Maple___Tar_spot", "Maple - Tar spot"),
    ("Birch___Leaf_miner", "Birch - Leaf miner"),
    ("Willow___Rust", "Willow - Rust"),
    ("Pine___Needle_blight", "Pine - Needle blight"),
    ("Cedar___Rust", "Cedar - Rust"),
    ("Elm___Dutch_elm", "Elm - Dutch elm disease"),
    ("Ash___Emerald_ash_borer", "Ash - Emerald ash borer damage"),
    ("Cherry_Tree___Leaf_spot", "Cherry Tree - Leaf spot"),
    ("Peach_Tree___Leaf_curl", "Peach Tree - Leaf curl"),
    
    # Medicinal Plants
    ("Ashwagandha___Leaf_spot", "Ashwagandha - Leaf spot"),
    ("Brahmi___Root_rot", "Brahmi - Root rot"),
    ("Tulsi_Green___Leaf_curl", "Green Tulsi - Leaf curl"),
    ("Stevia___Powdery_mildew", "Stevia - Powdery mildew"),
    ("Aloe_Barbadensis___Leaf_rot", "Aloe Barbadensis - Leaf rot"),
    
    # More Crops
    ("Sugarcane___Red_rot", "Sugarcane - Red rot"),
    ("Cotton___Boll_rot", "Cotton - Boll rot"),
    ("Jute___Stem_rot", "Jute - Stem rot"),
    ("Sunflower_Seed___Rust", "Sunflower - Rust"),
    ("Sesame___Leaf_spot", "Sesame - Leaf spot"),
]

# Get current max index
current_max = max(classes.values()) if classes else -1
start_index = current_max + 1

# Add new plants to classes
for i, (plant_key, description) in enumerate(new_plants):
    classes[plant_key] = start_index + i

# Add recommendations for new plants
recommendation_templates = {
    "Rust": "Apply fungicide containing mancozeb or copper. Remove infected leaves and improve air circulation.",
    "Leaf_blight": "Remove affected leaves, apply copper fungicide, and ensure proper spacing.",
    "Downy_mildew": "Avoid overhead watering, improve air circulation, and apply fungicide.",
    "Anthracnose": "Prune infected parts, apply copper fungicide, and ensure good drainage.",
    "Bacterial_wilt": "Remove infected plants, rotate crops, and use disease-free seeds.",
    "Leaf_spot": "Remove infected leaves, apply neem oil or copper fungicide, and improve air circulation.",
    "White_rust": "Apply copper fungicide and rotate crops. Remove infected plant parts.",
    "Powdery_mildew": "Apply sulfur spray, improve airflow, and ensure proper spacing.",
    "Bacterial_canker": "Prune infected branches, apply copper spray, and disinfect tools.",
    "Fruit_rot": "Remove infected fruits, apply fungicide, and improve air circulation.",
    "Leaf_curl": "Control pests (aphids, thrips), apply neem oil, and ensure proper nutrition.",
    "Brown_rot": "Remove infected fruits, apply fungicide, and improve air circulation.",
    "Bayoud": "Remove infected palms, use resistant varieties, and improve soil drainage.",
    "Peacock_spot": "Apply copper fungicide in fall and spring. Prune to improve air circulation.",
    "Blight": "Remove infected parts, apply fungicide, and ensure proper spacing.",
    "Alternaria": "Apply fungicide, remove infected leaves, and improve air circulation.",
    "Bacterial_blight": "Remove infected parts, apply copper spray, and disinfect tools.",
    "Blast": "Use resistant varieties, apply fungicide, and ensure proper water management.",
    "Ascochyta": "Use disease-free seeds, apply fungicide, and rotate crops.",
    "Fusarium": "Use resistant varieties, improve drainage, and rotate crops.",
    "Yellow_mosaic": "Control whiteflies, use virus-free seeds, and remove infected plants.",
    "Foot_rot": "Improve drainage, apply fungicide, and use disease-free planting material.",
    "Soft_rot": "Improve drainage, avoid waterlogging, and use disease-free rhizomes.",
    "Leaf_split": "Maintain consistent humidity, avoid drafts, and provide adequate water.",
    "Root_rot": "Improve drainage, reduce watering, and use well-draining soil mix.",
    "Leaf_drop": "Check for overwatering, ensure proper light, and maintain stable temperature.",
    "Browning": "Increase humidity, avoid direct sun, and check for pests.",
    "Flower_blight": "Remove infected flowers, apply fungicide, and improve air circulation.",
    "Botrytis": "Remove infected parts, improve air circulation, and avoid overhead watering.",
    "Fusarium_rot": "Remove infected bulbs, improve drainage, and use disease-free planting material.",
    "Tar_spot": "Rake and destroy fallen leaves, apply fungicide if severe.",
    "Leaf_miner": "Apply systemic insecticide, remove affected leaves, and use sticky traps.",
    "Needle_blight": "Prune infected branches, apply fungicide, and improve air circulation.",
    "Dutch_elm": "Remove infected trees immediately, use resistant varieties, and control bark beetles.",
    "Emerald_ash_borer": "Apply systemic insecticide, remove heavily infested trees, and monitor regularly.",
    "Red_rot": "Use disease-free setts, apply fungicide, and rotate crops.",
    "Boll_rot": "Improve air circulation, apply fungicide, and avoid excessive nitrogen.",
    "Stem_rot": "Improve drainage, apply fungicide, and use disease-free seeds.",
}

for plant_key, description in new_plants:
    # Extract disease name from plant key
    disease = plant_key.split('___')[1] if '___' in plant_key else "General"
    
    # Get recommendation based on disease type
    if disease in recommendation_templates:
        recommendations[plant_key] = recommendation_templates[disease]
    else:
        # Generic recommendation
        recommendations[plant_key] = f"Monitor plant health regularly. Remove affected parts, apply appropriate fungicide or pesticide, ensure proper watering and nutrition, and maintain good air circulation."

# Save updated files
with open('model/classes.json', 'w') as f:
    json.dump(classes, f, indent=2)

with open('model/recommendations.json', 'w') as f:
    json.dump(recommendations, f, indent=2)

print(f"✅ Added {len(new_plants)} new plants!")
print(f"✅ Total classes now: {len(classes)}")
print(f"✅ Recommendations updated: {len(recommendations)}")
print("\n⚠️  Don't forget to regenerate the model:")
print("   python create_dummy_model.py")


