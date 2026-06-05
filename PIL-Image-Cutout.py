from PIL import Image

# === Settings ===
image_path = '/Users/junpei/Downloads/Pokemon Pinball/Game Boy Advance - Pokemon Pinball_ Ruby & Sapphire - Miscellaneous - Pokedex.png'
output_prefix = "Pokemon-Pinball-RS-Dex"

# Image and cutout parameters
cut_w, cut_h = 48, 32                 # size of cut-out
start_x, start_y = 53, 21             # starting coordinates
step_y = 34                           # move down by 55 px each time
step_x = 276                          # move right by 276 px when reaching bottom

# Load image
img = Image.open(image_path)
img_w, img_h = img.size
print(f"Image size: {img_w} x {img_h}")

count = 137
x = start_x

while x + cut_w <= img_w:  # stop if cutout would go past the right edge
    y = start_y
    while y + cut_h <= img_h:  # stop if cutout would go past the bottom edge
        # Define crop box: (left, top, right, bottom)
        crop_box = (x, y, x + cut_w, y + cut_h)
        
        # Crop and save
        cropped = img.crop(crop_box)
        cropped.save(f"{output_prefix}-{count}.png")
        
        print(f"Saved {output_prefix}-{count}.png at ({x}, {y})")
        count += 1

        # Move down
        y += step_y

    # Finished going down, move right
    x += step_x
