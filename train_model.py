import os
import json
from pathlib import Path

import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau

"""
Train a real model using transfer learning (MobileNetV2) on your dataset.

Expected dataset layout (created by prepare_dataset.py):
data/
  train/<ClassName>/*.jpg
  val/<ClassName>/*.jpg
  test/<ClassName>/*.jpg   (optional)

Usage (PowerShell):
python train_model.py --data_dir data --img_size 128 --batch 32 --epochs 20
"""

import argparse


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--data_dir", default="data", help="Base data directory containing train/ and val/")
    p.add_argument("--img_size", type=int, default=128, help="Image size (height=width)")
    p.add_argument("--batch", type=int, default=32, help="Batch size")
    p.add_argument("--epochs", type=int, default=20, help="Max epochs")
    p.add_argument("--freeze_base", type=bool, default=True, help="Freeze base CNN layers initially")
    return p.parse_args()


def build_model(num_classes: int, img_size: int, freeze_base: bool) -> Model:
    base = MobileNetV2(weights="imagenet", include_top=False, input_shape=(img_size, img_size, 3))
    base.trainable = not freeze_base and False if num_classes < 5 else freeze_base is False
    # Default: freeze feature extractor for quick training
    base.trainable = False if freeze_base else True

    x = base.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation="relu")(x)
    x = Dropout(0.4)(x)
    outputs = Dense(num_classes, activation="softmax")(x)
    model = Model(inputs=base.input, outputs=outputs)
    model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
                  loss="categorical_crossentropy",
                  metrics=["accuracy"])
    return model


def main():
    args = parse_args()
    data_dir = Path(args.data_dir)
    train_dir = data_dir / "train"
    val_dir = data_dir / "val"
    assert train_dir.exists() and val_dir.exists(), "Expected data/train and data/val folders."

    img_size = (args.img_size, args.img_size)

    train_gen = ImageDataGenerator(
        rescale=1.0 / 255.0,
        rotation_range=20,
        width_shift_range=0.1,
        height_shift_range=0.1,
        zoom_range=0.15,
        horizontal_flip=True,
        fill_mode="nearest",
    )
    val_gen = ImageDataGenerator(rescale=1.0 / 255.0)

    train_flow = train_gen.flow_from_directory(
        str(train_dir), target_size=img_size, batch_size=args.batch, class_mode="categorical"
    )
    val_flow = val_gen.flow_from_directory(
        str(val_dir), target_size=img_size, batch_size=args.batch, class_mode="categorical", shuffle=False
    )

    num_classes = len(train_flow.class_indices)

    # Save classes.json compatible with the app (class_name -> index)
    os.makedirs("model", exist_ok=True)
    classes_path = Path("model/classes.json")
    with classes_path.open("w", encoding="utf-8") as f:
        json.dump(train_flow.class_indices, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved class mapping to {classes_path}")

    model = build_model(num_classes, args.img_size, freeze_base=True)

    ckpt = ModelCheckpoint(
        "model/plant_model.h5",
        monitor="val_accuracy",
        save_best_only=True,
        verbose=1
    )
    early = EarlyStopping(monitor="val_accuracy", patience=5, restore_best_weights=True, verbose=1)
    reduce = ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=2, min_lr=1e-6, verbose=1)

    history = model.fit(
        train_flow,
        epochs=args.epochs,
        validation_data=val_flow,
        callbacks=[ckpt, early, reduce]
    )

    print("✅ Training complete. Best model saved to model/plant_model.h5")


if __name__ == "__main__":
    main()



