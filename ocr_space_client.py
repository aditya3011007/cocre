import os
import requests
from dotenv import load_dotenv

load_dotenv()

def extract_spanish_text(image_path):
    api_key = os.getenv("OCR_SPACE_API_KEY")
    url_api = "https://api.ocr.space/parse/image"

    with open(image_path, 'rb') as f:
        image_data = f.read()

    payload = {
    'apikey': api_key,
    'language': 'spa',  # Spanish
    'filetype': 'png',  # explicitly tell OCR.Space your image type
}

    files = {'file': image_data}

    response = requests.post(url_api, files=files, data=payload)

    # Print raw text to debug in case it’s not JSON
    try:
        result = response.json()
    except Exception:
        print("⚠️ Raw response (not JSON):")
        print(response.text)
        raise

    if result.get('IsErroredOnProcessing'):
        raise Exception(result.get('ErrorMessage', 'OCR failed'))

    parsed_results = result.get('ParsedResults')
    if not parsed_results:
        raise Exception("No parsed results returned from OCR API.")

    parsed_text = parsed_results[0].get('ParsedText', '').strip()
    return parsed_text
