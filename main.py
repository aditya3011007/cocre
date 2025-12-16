from ocr_space_client import extract_spanish_text
from translator_client import translate_to_english, translate_auto_detect  # updated translator
from japanese_ocr_client import extract_japanese_text
from hindi_ocr import extract_hindi_text  # new file for Tesseract OCR
import os

def main():
    print("Select the language in the image:")
    print("1. Spanish")
    print("2. Japanese")
    print("3. Hindi")
    print("4. Auto Detect (Detect & Translate Automatically)")

    choice = input("Enter your choice (1–4): ").strip()
    image_path = input("Enter image file name (with extension): ").strip()

    # --- Spanish ---
    if choice == "1":
        print("\nExtracting Spanish text...")
        text = extract_spanish_text(image_path)
        print("\nDetected text:\n", text)
        print("\nTranslating to English...")
        english_translation = translate_to_english(text)
        print("\nEnglish Translation:\n", english_translation)

    # --- Japanese ---
    elif choice == "2":
        print("\nExtracting Japanese text...")
        text = extract_japanese_text(image_path)
        print("\nDetected text:\n", text)
        print("\nTranslating to English...")
        english_translation = translate_to_english(text)
        print("\nEnglish Translation:\n", english_translation)

    # --- Hindi ---
    elif choice == "3":
        print("\nExtracting Hindi text...")
        text = extract_hindi_text(image_path)
        print("\nDetected text:\n", text)
        print("\nTranslating to English...")
        english_translation = translate_to_english(text)
        print("\nEnglish Translation:\n", english_translation)

    # --- Auto Detect ---
    elif choice == "4":
        print("\nRunning Auto Detect OCR...")
        text = ""

        # Try each OCR engine in order until one succeeds
        try:
            text = extract_spanish_text(image_path)
            if not text.strip():
                text = extract_japanese_text(image_path)
            if not text.strip():
                text = extract_hindi_text(image_path)
        except Exception as e:
            print("Error during OCR:", e)

        if not text.strip():
            print("\n❌ No readable text detected from any OCR source.")
            return

        print("\n✅ Detected text:\n", text)
        print("\nDetecting language and translating to English...")

        detected_lang, english_translation = translate_auto_detect(text)
        print(f"\n🌐 Detected Language: {detected_lang}")
        print("\nEnglish Translation:\n", english_translation)

    else:
        print("❌ Invalid choice.")


if __name__ == "__main__":
    main()
