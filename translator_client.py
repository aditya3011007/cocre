import os
import requests
import html
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_TRANSLATE_API_KEY")
DETECT_URL = "https://translation.googleapis.com/language/translate/v2/detect"
TRANSLATE_URL = "https://translation.googleapis.com/language/translate/v2"

def detect_language(text):
    """
    Returns detected language code (e.g. 'ja', 'es') or None on failure.
    """
    if not GOOGLE_API_KEY:
        print("⚠️ GOOGLE_TRANSLATE_API_KEY not set in .env")
        return None

    try:
        resp = requests.post(
            f"{DETECT_URL}?key={GOOGLE_API_KEY}",
            data={"q": text}
        )
        resp.raise_for_status()
        jr = resp.json()
        detections = jr.get("data", {}).get("detections", [])
        if detections and detections[0]:
            lang = detections[0][0].get("language")
            print(f"🔎 Detected language: {lang}")
            return lang
    except Exception as e:
        print("❌ Language detection failed:", e)
    return None


def translate_to_english(text):
    """
    Translates `text` to English using Google Translate REST API.
    Returns translated string. Raises Exception on hard failure.
    """
    if not text:
        return ""

    if GOOGLE_API_KEY:
        src = detect_language(text)
        if src == "en":
            print("ℹ️ Text already in English — skipping translation.")
            return text

        payload = {"q": text, "target": "en"}
        if src:
            payload["source"] = src

        try:
            resp = requests.post(f"{TRANSLATE_URL}?key={GOOGLE_API_KEY}", data=payload, timeout=30)
            resp.raise_for_status()
            jr = resp.json()
            translations = jr.get("data", {}).get("translations", [])
            if translations:
                translated = translations[0].get("translatedText", "")
                return html.unescape(translated)
            else:
                raise Exception("No translations returned by Google API.")
        except Exception as e:
            print("❌ Google Translate REST call failed:", e)
    else:
        print("⚠️ No GOOGLE_TRANSLATE_API_KEY found; trying fallback translator.")

    # --- Fallback using googletrans (unofficial) ---
    try:
        from googletrans import Translator
        translator = Translator()
        res = translator.translate(text, src='auto', dest='en')
        print("🔁 Fallback translator used (googletrans). Detected:", res.src)
        return res.text
    except Exception as e:
        print("❌ Fallback translator failed:", e)

    raise Exception("Translation failed using both Google REST API and fallback.")


def translate_auto_detect(text):
    """
    Automatically detect the text’s language and translate it to English.
    Returns (detected_language, translated_text).
    """
    if not text.strip():
        return None, ""

    # Use Google official API if available
    if GOOGLE_API_KEY:
        detected_lang = detect_language(text)
        payload = {"q": text, "target": "en"}
        try:
            resp = requests.post(f"{TRANSLATE_URL}?key={GOOGLE_API_KEY}", data=payload, timeout=30)
            resp.raise_for_status()
            jr = resp.json()
            translations = jr.get("data", {}).get("translations", [])
            if translations:
                translated = html.unescape(translations[0].get("translatedText", ""))
                return detected_lang or "auto", translated
        except Exception as e:
            print("❌ Google auto-detect translate failed:", e)

    # Fallback to googletrans
    try:
        from googletrans import Translator
        translator = Translator()
        res = translator.translate(text, src='auto', dest='en')
        return res.src, res.text
    except Exception as e:
        print("❌ Fallback translator failed:", e)

    return None, text
