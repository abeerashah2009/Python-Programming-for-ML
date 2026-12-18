import numpy as np
from PIL import Image, ImageDraw

x = np.linspace(0, 255, 200, dtype=np.uint8)
arr = np.zeros((120, 200, 3), dtype=np.uint8)
arr[:, :, 0] = x
arr[:, :, 1] = np.linspace(0, 255, 120, dtype=np.uint8)[:, None]

img = Image.fromarray(arr)
ImageDraw.Draw(img).ellipse((10, 10, 70, 50), fill=(255, 255, 255))
img.save("sample_image.png")

print("Image created:", img.size, img.mode)
