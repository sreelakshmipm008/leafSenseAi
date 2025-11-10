"""
Update common names file with all plants from classes.json
"""
import json

# Read existing common names
with open('model/plant_common_names.json', 'r', encoding='utf-8') as f:
    common_names = json.load(f)

# Read all plant classes
with open('model/classes.json', 'r') as f:
    classes = json.load(f)

# Extract unique plant names
plant_names = set()
for key in classes.keys():
    plant_name = key.split('___')[0] if '___' in key else key
    plant_names.add(plant_name)

# Add missing common names
new_common_names = {
    # New Vegetables
    "Corn": "Corn / Maize",
    "Broccoli": "Broccoli",
    "Bell_Pepper": "Bell Pepper / Capsicum",
    "Zucchini": "Zucchini / Courgette",
    "Squash": "Squash",
    "Sweet_Potato": "Sweet Potato",
    "Turnip": "Turnip",
    "Kale": "Kale",
    "Celery": "Celery",
    "Asparagus": "Asparagus",
    "Artichoke": "Artichoke",
    "Brussels_Sprouts": "Brussels Sprouts",
    
    # New Fruits
    "Avocado": "Avocado",
    "Kiwi": "Kiwi",
    "Blueberry": "Blueberry",
    "Raspberry": "Raspberry",
    "Blackberry": "Blackberry",
    "Cranberry": "Cranberry",
    "Peach": "Peach",
    "Apricot": "Apricot",
    "Fig": "Fig",
    "Date": "Date Palm",
    "Olive": "Olive",
    
    # Nuts
    "Almond": "Almond",
    "Walnut": "Walnut",
    "Pistachio": "Pistachio",
    "Hazelnut": "Hazelnut",
    "Peanut": "Peanut / Groundnut",
    
    # Grains & Legumes
    "Wheat": "Wheat",
    "Rice": "Rice",
    "Soybean": "Soybean",
    "Lentil": "Lentil",
    "Chickpea": "Chickpea / Garbanzo",
    "Black_Gram": "Black Gram / Urad Dal",
    "Green_Gram": "Green Gram / Moong Dal",
    
    # Spices & Herbs
    "Fenugreek": "Fenugreek / Methi",
    "Coriander": "Coriander / Cilantro",
    "Parsley": "Parsley",
    "Oregano": "Oregano",
    "Thyme": "Thyme",
    "Sage": "Sage",
    "Dill": "Dill",
    "Fennel": "Fennel",
    "Cumin": "Cumin",
    "Mustard": "Mustard",
    "Black_Pepper": "Black Pepper",
    "Cardamom": "Cardamom",
    "Turmeric": "Turmeric",
    "Ginger": "Ginger",
    "Cinnamon": "Cinnamon",
    
    # More Indoor Plants
    "Monstera": "Monstera / Swiss Cheese Plant",
    "Fiddle_Leaf_Fig": "Fiddle Leaf Fig",
    "Bird_of_Paradise": "Bird of Paradise",
    "String_of_Pearls": "String of Pearls",
    "Pothos_Golden": "Golden Pothos",
    "Monstera_Deliciosa": "Monstera Deliciosa",
    "Ficus": "Ficus / Weeping Fig",
    "Schefflera": "Schefflera / Umbrella Tree",
    "Dieffenbachia": "Dieffenbachia / Dumb Cane",
    "Aglaonema": "Aglaonema / Chinese Evergreen",
    
    # More Flowering Plants
    "Azalea": "Azalea",
    "Camellia": "Camellia",
    "Magnolia": "Magnolia",
    "Wisteria": "Wisteria",
    "Hydrangea": "Hydrangea",
    "Peony": "Peony",
    "Iris": "Iris",
    "Gladiolus": "Gladiolus",
    "Aster": "Aster",
    "Snapdragon": "Snapdragon",
    "Impatiens": "Impatiens",
    "Vinca": "Vinca / Periwinkle",
    
    # More Trees
    "Oak": "Oak",
    "Maple": "Maple",
    "Birch": "Birch",
    "Willow": "Willow",
    "Pine": "Pine",
    "Cedar": "Cedar",
    "Elm": "Elm",
    "Ash": "Ash",
    "Cherry_Tree": "Cherry Tree",
    "Peach_Tree": "Peach Tree",
    
    # Medicinal Plants
    "Ashwagandha": "Ashwagandha",
    "Brahmi": "Brahmi",
    "Tulsi_Green": "Green Tulsi",
    "Stevia": "Stevia",
    "Aloe_Barbadensis": "Aloe Barbadensis",
    
    # More Crops
    "Sugarcane": "Sugarcane",
    "Cotton": "Cotton",
    "Jute": "Jute",
    "Sunflower_Seed": "Sunflower",
    "Sesame": "Sesame",
}

# Update common_names with new entries
for plant, common in new_common_names.items():
    if plant not in common_names:
        common_names[plant] = common

# For plants not in our mapping, create a formatted version
for plant_name in plant_names:
    if plant_name not in common_names:
        # Create a nice formatted name
        formatted = plant_name.replace('_', ' ').title()
        common_names[plant_name] = formatted

# Save updated file
with open('model/plant_common_names.json', 'w', encoding='utf-8') as f:
    json.dump(common_names, f, indent=2, ensure_ascii=False)

print(f"✅ Updated common names file!")
print(f"✅ Total plant mappings: {len(common_names)}")
print(f"✅ Unique plants in classes: {len(plant_names)}")


