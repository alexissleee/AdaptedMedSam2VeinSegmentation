import os
from PIL import Image

# === CONFIG ===
data_root = "2d_data"
imgs_dir = os.path.join(data_root, "imgs_resized")

output_root = "2d_data/imgs_resized_jpeg"
os.makedirs(output_root, exist_ok=True)

for filename in os.listdir(imgs_dir):
    if filename.lower().endswith(".bmp"):
        bmp_path = os.path.join(imgs_dir, filename)
        img = Image.open(bmp_path)

        # Convert to RGB if needed (BMP can be paletted)
        if img.mode != "RGB":
            img = img.convert("RGB")

        # Save as JPEG
        jpeg_filename = os.path.splitext(filename)[0] + ".jpg"
        jpeg_path = os.path.join(output_root, jpeg_filename)
        img.save(jpeg_path, "JPEG", quality=95)

print("Conversion complete!")