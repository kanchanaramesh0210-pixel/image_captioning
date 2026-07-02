# Image Captioning Project
# Task 3 - AI Internship
# This project uses a pre-trained model to generate captions for images

# First install these libraries:
# pip install transformers pillow requests torch

from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import requests

# Load the pre-trained BLIP model
# BLIP is a model that can understand images and generate captions
print("Loading the AI model... please wait")
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
print("Model loaded successfully!")
print()

def generate_caption(image_path):
    # Check if the input is a URL or a local file
    if image_path.startswith("http"):
        # Load image from internet
        image = Image.open(requests.get(image_path, stream=True).raw).convert("RGB")
    else:
        # Load image from computer
        image = Image.open(image_path).convert("RGB")

    # Process the image so the model can understand it
    inputs = processor(image, return_tensors="pt")

    # Generate the caption using the model
    output = model.generate(**inputs, max_new_tokens=50)

    # Convert the output back to text
    caption = processor.decode(output[0], skip_special_tokens=True)

    return caption


# Main program
print("=" * 40)
print("   IMAGE CAPTIONING AI")
print("=" * 40)
print()

while True:
    print("What do you want to do?")
    print("1. Caption an image from the internet (URL)")
    print("2. Caption an image from my computer")
    print("3. Exit")
    print()

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        url = input("Paste the image URL: ")
        print()
        print("Generating caption...")
        caption = generate_caption(url)
        print()
        print("Caption:", caption)
        print()

    elif choice == "2":
        path = input("Enter the image file path (example: C:/images/cat.jpg): ")
        print()
        print("Generating caption...")
        caption = generate_caption(path)
        print()
        print("Caption:", caption)
        print()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2 or 3")
        print()
