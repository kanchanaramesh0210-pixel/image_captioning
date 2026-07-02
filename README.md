# Image Captioning AI

A Python project that uses Salesforce's BLIP (Bootstrapping Language-Image Pre-training) model to automatically generate captions for images — either from a URL or a local file on your computer.

## Features

- Generate captions for images from the internet (via URL)
- Generate captions for images stored locally on your computer
- Simple command-line menu interface
- Uses Hugging Face's pre-trained BLIP model — no training required

## Requirements

- Python 3.8 or higher
- Internet connection (for first-time model download, and for URL-based images)

## Setup

1. Clone this repository or download the files.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

Note: `torch` is a large library, so this may take a few minutes to install.

## Usage

Run the script:

```bash
python image_captioning.py
```

You'll see a menu with three options:

```
1. Caption an image from the internet (URL)
2. Caption an image from my computer
3. Exit
```

- **Option 1**: Paste a direct image URL (e.g. ending in `.jpg` or `.png`).
- **Option 2**: Enter the file path to an image on your computer (e.g. `C:/images/cat.jpg`).
- **Option 3**: Exit the program.

## How It Works

1. The script loads Salesforce's pre-trained `blip-image-captioning-base` model using the Hugging Face `transformers` library.
2. When you provide an image (URL or local file), it's loaded and converted to RGB format using `Pillow`.
3. The image is processed into a format the model understands.
4. The BLIP model generates a caption based on the image content.
5. The caption is decoded back into readable text and displayed.

## Notes

- The first time you run the script, it will download the BLIP model (a few hundred MB) from Hugging Face. This is a one-time download — future runs will load instantly from your local cache.
- You may see a warning about "unauthenticated requests to the HF Hub" — this is safe to ignore and does not block the program from working.

## Project Info

This project was built as part of an AI internship, focused on practicing:
- Working with pre-trained deep learning models
- Using the Hugging Face `transformers` library
- Building simple, user-friendly command-line programs in Python
