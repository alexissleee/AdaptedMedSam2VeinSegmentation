import os
import re
import numpy as np
import imageio.v2 as imageio
import nibabel as nib
from collections import defaultdict
import pdb
import cv2


def resize_imgs(input_dir, output_dir):
    for filename in os.listdir(input_dir):

        path = os.path.join(input_dir, filename)

        img = cv2.imread(path)

        # Resize to (width, height) = (512, 512)
        resized = cv2.resize(img, (512, 512), interpolation=cv2.INTER_AREA)

        out_path = os.path.join(output_dir, filename)
        cv2.imwrite(out_path, resized)

        print("Saved:", out_path)

# === CONFIG ===
data_root = "2d_data"
imgs_dir = os.path.join(data_root, "imgs")
masks_dir = os.path.join(data_root, "masks")

output_root = "data/RECIST_train_npz" # exists
imagesTr = os.path.join(output_root, "imagesTr")

# resize imgs
imgs_resized_dir = os.path.join(data_root, "imgs_resized")
os.makedirs(imgs_resized_dir, exist_ok=True)
resize_imgs(imgs_dir, imgs_resized_dir)

# resize masks
masks_resized_dir = os.path.join(data_root, "masks_resized")
os.makedirs(masks_resized_dir, exist_ok=True)
resize_imgs(masks_dir, masks_resized_dir)


output_dir = "data/RECIST_train_npz"


# Collect all BMP files
image_files = [f for f in os.listdir(imgs_resized_dir) if f.lower().endswith(".bmp")]

# Group files by series (series = part after first '_')
series_dict = defaultdict(list)
for f in image_files:
    base = os.path.splitext(f)[0]          # e.g., '000_Cube15'
    slice_num, series_name = base.split('_', 1)
    series_dict[series_name].append((int(slice_num), f))

# Sort each series by slice number
for series_name in series_dict:
    series_dict[series_name] = sorted(series_dict[series_name], key=lambda x: x[0])

# Process each series separately
for series_name, slices in series_dict.items():
    imgs = []
    gts = []
    for slice_num, img_file in slices:
        # Derive mask filename
        base_name = os.path.splitext(img_file)[0]
        mask_file = base_name + "_mask.png"

        img_path = os.path.join(imgs_resized_dir, img_file)
        mask_path = os.path.join(masks_resized_dir, mask_file)

        if not os.path.exists(mask_path):
            raise FileNotFoundError(f"Mask not found for {img_file}")

        # Load image and mask
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE).astype(np.float32)
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE).astype(np.uint8)

        # Optional: sanity check mask values
        if not set(np.unique(mask)).issubset({0, 1, 2}):
            raise ValueError(f"Unexpected mask values in {mask_file}")

        imgs.append(img)
        gts.append(mask)

    # Convert to arrays
    imgs = np.array(imgs)
    gts = np.array(gts)

    # Metadata placeholders
    spacing = [1.0, 1.0, 1.0]
    direction = [0.0]*9
    origin = [0.0, 0.0, 0.0]

    # Save .npz for this series
    output_path = os.path.join(output_dir, f"{series_name}.npz")
    np.savez_compressed(output_path, imgs=imgs, gts=gts,
                        spacing=spacing, direction=direction, origin=origin)

    print(f"Saved {output_path} | images shape: {imgs.shape}, masks shape: {gts.shape}")