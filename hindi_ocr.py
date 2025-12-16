import pytesseract
from PIL import Image

# Explicitly set Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_hindi_text(image_path):
    try:
        text = pytesseract.image_to_string(Image.open(image_path), lang="hin")
        return text.strip()
    except Exception as e:
        print(f"❌ Hindi OCR error: {e}")
        return ""
