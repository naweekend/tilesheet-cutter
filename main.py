from PIL import Image
from random import randint
import os

img = Image.open("./pieces.png")
width, height = img.size

columns = int(input("Enter number of columns: "))
rows = int(input("Enter number of rows: "))

tile_size = {
  "width": width / columns,
  "height": height / rows
}

image_idx = 0
# create a dir for the images
rand_dir_name = f"output_{randint(1, 10000)}"
dir = os.mkdir(rand_dir_name)

for c in range(columns):
  for r in range(rows):
    # .crop(left, upper, right, lower)
    left = c * tile_size["width"]
    upper = r * tile_size["height"]
    right = left + tile_size["width"]
    lower = upper + tile_size["height"]
    cropped_img = img.crop((left, upper, right, lower))
    image_idx += 1

    # the :03d is a special format string code that makes the number have leading zeros upto 3 digits, so 1 = 001, 10 = 010, 100 = 100
    cropped_img.save(f"./{rand_dir_name}/image_{image_idx:03d}.png")