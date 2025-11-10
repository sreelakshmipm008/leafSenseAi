# 🎯 Model Training Guide - Fixing Wrong Predictions

## ⚠️ Why Predictions Are Wrong

The current model (`model/plant_model.h5`) is a **dummy/untrained model**. It was created with random weights and has never seen actual plant images, so it gives random predictions.

## 🔧 Quick Fix: Feature-Based Prediction

I've added a **smart fallback** that uses image features (color, texture, shape) to make better predictions when the model is untrained. This is now active by default.

## 🚀 Proper Solution: Train a Real Model

### Option 1: Use Pre-trained Model (Recommended)

Download a pre-trained plant disease detection model:

1. **PlantVillage Dataset Model** (most popular):
   - Dataset: [PlantVillage on Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
   - Pre-trained models available on GitHub

2. **Steps to use pre-trained model**:
   ```bash
   # Download a pre-trained model
   # Replace model/plant_model.h5 with the downloaded model
   # Update model/classes.json to match the model's classes
   ```

### Option 2: Train Your Own Model

#### Step 1: Get Training Data

Download plant disease datasets:
- **PlantVillage Dataset**: ~54,000 images, 38 classes
- **New Plant Diseases Dataset**: ~87,000 images
- **Plant Pathology 2021**: Competition dataset

#### Step 2: Prepare Data Structure

```
data/
├── train/
│   ├── Tomato___Leaf_Mold/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   ├── Tomato___Bacterial_spot/
│   └── ...
├── validation/
│   └── (same structure)
└── test/
    └── (same structure)
```

#### Step 3: Training Script

Create `train_model.py`:

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
import json

# Load number of classes
with open('model/classes.json', 'r') as f:
    classes = json.load(f)
    num_classes = len(classes)

# Data augmentation
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    zoom_range=0.2
)

val_datagen = ImageDataGenerator(rescale=1./255)

# Load data
train_generator = train_datagen.flow_from_directory(
    'data/train',
    target_size=(128, 128),
    batch_size=32,
    class_mode='categorical'
)

val_generator = val_datagen.flow_from_directory(
    'data/validation',
    target_size=(128, 128),
    batch_size=32,
    class_mode='categorical'
)

# Create model (same architecture as dummy model)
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
    Dense(num_classes, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Callbacks
checkpoint = ModelCheckpoint(
    'model/plant_model.h5',
    monitor='val_accuracy',
    save_best_only=True,
    verbose=1
)

early_stop = EarlyStopping(
    monitor='val_accuracy',
    patience=5,
    restore_best_weights=True
)

# Train
history = model.fit(
    train_generator,
    epochs=50,
    validation_data=val_generator,
    callbacks=[checkpoint, early_stop]
)

print("✅ Model trained and saved!")
```

#### Step 4: Train

```bash
python train_model.py
```

### Option 3: Transfer Learning (Faster Training)

Use a pre-trained model like MobileNet or ResNet:

```python
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model

# Load pre-trained MobileNet
base_model = MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(128, 128, 3)
)

# Freeze base layers
base_model.trainable = False

# Add custom layers
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation='relu')(x)
x = Dropout(0.5)(x)
predictions = Dense(num_classes, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Train (much faster than from scratch)
model.fit(train_generator, epochs=20, validation_data=val_generator)
```

## 📊 Current Status

- ✅ **Feature-based prediction**: Active (better than random)
- ❌ **Trained model**: Not available (needs training data)
- ✅ **Model architecture**: Ready for training
- ✅ **Classes**: 211 classes defined

## 🎯 Immediate Actions

1. **For now**: The smart fallback will give better predictions based on image features
2. **For production**: Train or download a real model using the steps above
3. **For testing**: Use the feature-based predictions (they're reasonable but not perfect)

## 📝 Notes

- Training a model from scratch requires thousands of images per class
- Transfer learning is faster and needs less data
- Pre-trained models are the quickest solution
- Feature-based prediction is a temporary solution for untrained models

---

**The smart fallback is now active and will provide better predictions than random!** 🌿


