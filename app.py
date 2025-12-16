import streamlit as st
from PIL import Image
import pytesseract
import requests
import base64
from translator_client import translate_to_english

# --- Configuration ---
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Hugging Face OCR for Japanese/Spanish
HF_URL = "https://detomo-japanese-ocr.hf.space/run/predict"

def extract_text_tesseract(image, lang_code):
    """Use local Tesseract OCR"""
    try:
        return pytesseract.image_to_string(image, lang=lang_code).strip()
    except Exception as e:
        return f" Error: {e}"

def extract_text_hf(image, lang):
    """Use Hugging Face OCR API"""
    # Convert RGBA to RGB if necessary (JPEG doesn't support transparency)
    if image.mode == 'RGBA':
        # Create a white background
        rgb_image = Image.new('RGB', image.size, (255, 255, 255))
        rgb_image.paste(image, mask=image.split()[3])  # Use alpha channel as mask
        image = rgb_image
    
    # Save image to a temporary file
    image.save("temp.png", "PNG")
    
    # Read image and encode in base64
    with open("temp.png", "rb") as f:
        image_bytes = f.read()
        encoded_image = base64.b64encode(image_bytes).decode("utf-8")
    
    # Prepare payload for Gradio "run/predict" endpoint
    payload = {
        "data": [f"data:image/png;base64,{encoded_image}"]
    }
    
    # Send request to the model endpoint
    response = requests.post(HF_URL, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        # Extract text from response
        try:
            extracted_text = result["data"][0]
        except Exception:
            extracted_text = str(result)
        return extracted_text
    else:
        return f"API error: {response.status_code} - {response.text}"

# --- Streamlit UI ---
st.set_page_config(page_title="Multilingual OCR Translator", layout="centered")

st.title("📘 Multilingual OCR & Translator")
st.write("Upload an image and extract text in Japanese, Spanish, or Hindi — then translate it to English.")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
language = st.selectbox(
    "Select the language in the image",
    ("Japanese 🇯🇵", "Spanish 🇪🇸", "Hindi 🇮🇳")
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width="stretch")

    if st.button("Process Image"):
        with st.spinner("Extracting text..."):
            if "Japanese" in language:
                text = extract_text_hf(image, "japanese")
            elif "Spanish" in language:
                text = extract_text_hf(image, "spanish")
            else:
                text = extract_text_tesseract(image, "hin")

        st.subheader("Extracted Text:")
        st.text_area("Extracted Text", text, height=150, label_visibility="hidden")

        if text.strip():
            with st.spinner("Translating to English..."):
                translated = translate_to_english(text)
            st.subheader("🌍 Translated to English:")
            st.text_area("Translation", translated, height=150, label_visibility="hidden")
        else:
            st.warning("No text detected in the image.")



