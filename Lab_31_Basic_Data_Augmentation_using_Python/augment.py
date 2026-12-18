from PIL import Image

image = Image.open("sample_image.png")

rotated = image.rotate(90, expand=True)
rotated.save("out_rotated.png")

flipped = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
flipped.save("out_flipped.png")

print("Original:", image.size)
print("Rotated:", rotated.size)
print("Flipped:", flipped.size)

assert rotated.size == (120, 200)
assert flipped.size == (200, 120)
print("IMAGE AUGMENTATION PASSED")
