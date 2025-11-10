# create_dummy_model.py
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import os
import json

# ✅ Load classes.json to get the correct number of classes
classes_path = 'model/classes.json'
if os.path.exists(classes_path):
    with open(classes_path, 'r') as f:
        classes = json.load(f)
        num_classes = len(classes)
        print(f"✅ Found {num_classes} classes in classes.json")
else:
    num_classes = 118  # Default fallback
    print(f"⚠️  classes.json not found, using default: {num_classes} classes")

# ✅ Define a simple CNN model (dummy) - matching prediction.py image size (128x128)
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 3)),
    MaxPooling2D(2, 2),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Flatten(),
    Dense(256, activation='relu'),
    Dropout(0.5),
    Dense(128, activation='relu'),
    Dropout(0.3),
    Dense(num_classes, activation='softmax')  # Match actual number of classes
])

# ✅ Compile (so TensorFlow recognizes it)
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# ✅ Create model directory if not exists
os.makedirs('model', exist_ok=True)

# ✅ Save model to model/plant_model.h5
model.save('model/plant_model.h5')

print(f"✅ Dummy model created and saved at: model/plant_model.h5")
print(f"   Model architecture: Input (128x128x3) -> {num_classes} classes")
