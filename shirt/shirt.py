import sys
import os
from PIL import Image, ImageOps

# 1. Check argumen length
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_image = sys.argv[1]
output_image = sys.argv[2]
_, ext1 = os.path.splitext(input_image)
_, ext2 = os.path.splitext(output_image)

valid_extensions = [".jpg", ".jpeg", ".png"]
if ext1.lower() not in valid_extensions:
    sys.exit("Invalid input")
if ext2.lower() not in valid_extensions:
    sys.exit("Invalid output")

if ext1.lower() != ext2.lower():
    sys.exit("Input and output have different extensions")

try:

    shirt = Image.open("shirt.png")
    shirt_size = shirt.size
    photo = Image.open(input_image)
    photo = ImageOps.fit(photo, shirt_size)
    photo.paste(shirt, shirt)
    photo.save(output_image)

except FileNotFoundError:
    sys.exit("Input does not exist")