import requests
import base64
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def encode_image(image_path):
    """Encode image to base64 string."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def test_paddleocr_api():
    """Test PaddleOCR API with a sample image."""

    # Prepare image
    image_path = Path("tests/testcase/test1.jpg")
    image_base64 = encode_image(image_path)

    # API endpoint and headers
    url = "https://api.runpod.ai/v2/5gr5fxrdmpx9kg/runsync"
    api_key = os.getenv("RUNPOD_SECRET_KEY")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    # Request payload
    data = {
        "input": {
            "image": image_base64
        }
    }

    # Send request
    response = requests.post(url, headers=headers, json=data)

    # Print results
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

    return response

if __name__ == "__main__":
    test_paddleocr_api()
