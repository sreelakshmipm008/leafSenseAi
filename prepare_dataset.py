import os
import shutil
import random
from pathlib import Path

"""
Prepare dataset directory into train/val/test splits expected by train_model.py

Expected source structure (any one-level class folders):
source_dir/
  ClassA/
    img1.jpg
    ...
  ClassB/
    ...

Output structure:
data/
  train/ClassA, train/ClassB, ...
  val/ClassA,   val/ClassB, ...
  test/ClassA,  test/ClassB, ...

Usage (PowerShell):
python prepare_dataset.py --source "C:/path/to/your/dataset" --train 0.8 --val 0.1 --test 0.1
"""

import argparse


def copy_subset(files, dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    for f in files:
        shutil.copy2(f, dst_dir)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, help="Folder with class subfolders")
    parser.add_argument("--out", default="data", help="Output base directory")
    parser.add_argument("--train", type=float, default=0.8, help="Train split ratio")
    parser.add_argument("--val", type=float, default=0.1, help="Validation split ratio")
    parser.add_argument("--test", type=float, default=0.1, help="Test split ratio")
    parser.add_argument("--exts", nargs="+", default=[".jpg", ".jpeg", ".png", ".bmp", ".webp"], help="Allowed extensions")
    args = parser.parse_args()

    assert abs((args.train + args.val + args.test) - 1.0) < 1e-6, "Splits must sum to 1"

    source = Path(args.source)
    out = Path(args.out)
    splits = ["train", "val", "test"]

    for cls_dir in [d for d in source.iterdir() if d.is_dir()]:
        cls = cls_dir.name
        files = [str(p) for p in cls_dir.rglob("*") if p.suffix.lower() in args.exts]
        if not files:
            continue
        random.shuffle(files)

        n = len(files)
        n_train = int(n * args.train)
        n_val = int(n * args.val)
        n_test = n - n_train - n_val

        splits_files = {
            "train": files[:n_train],
            "val": files[n_train:n_train + n_val],
            "test": files[n_train + n_val:],
        }

        for split in splits:
            dst = out / split / cls
            copy_subset(splits_files[split], str(dst))

    print(f"✅ Dataset prepared under: {out.resolve()}")


if __name__ == "__main__":
    main()



