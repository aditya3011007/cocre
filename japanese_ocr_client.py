import requests
import base64

def extract_japanese_text(image_path):
    # Read image and encode in base64
    with open(image_path, "rb") as f:
        image_bytes = f.read()
        encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    # Prepare payload for Gradio "run/predict" endpoint
    payload = {
        "data": [f"data:image/png;base64,{encoded_image}"]
    }

    # Send request to the model endpoint
    response = requests.post("https://detomo-japanese-ocr.hf.space/run/predict", json=payload)

    if response.status_code != 200:
        raise Exception(f"Request failed: {response.status_code}\n{response.text}")

    result = response.json()

    # Depending on how the Gradio app is built, output text may be under result["data"][0]
    try:
        extracted_text = result["data"][0]
    except Exception:
        extracted_text = result

    return extracted_text
