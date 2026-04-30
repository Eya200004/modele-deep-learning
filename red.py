from PIL import Image

# Ouvrir l'image
img = Image.open("image.png")

# Redimensionner
img_resized = img.resize((256, 256))

# Sauvegarder
img_resized.save("image_256.png")