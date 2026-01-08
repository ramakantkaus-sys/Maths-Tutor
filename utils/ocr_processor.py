import pytesseract
from PIL import Image
from config import Config
import os
import sys

# Set tesseract cmd if on windows and not in path
if os.name == 'nt' and hasattr(Config, 'TESSERACT_CMD'):
     pytesseract.pytesseract.tesseract_cmd = Config.TESSERACT_CMD

def extract_text_from_image(image_path: str) -> str:
    """
    Extract text from an image using Tesseract OCR.
    """
    if not os.path.exists(image_path):
        return "Error: Image file not found."

    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f"Error during OCR: {e}. Please ensure Tesseract is installed and configured."
