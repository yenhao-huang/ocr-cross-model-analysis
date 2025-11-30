import base64
import os
import requests
from pathlib import Path


class BaseOCR:
    """
    Base OCR wrapper class using OpenRouter API
    Provides OCR functionality through various vision-language models
    """

    def __init__(self, api_key=None):
        """
        Initialize Base OCR with OpenRouter API

        Args:
            api_key (str): OpenRouter API key. If None, will look for OPENROUTER_API_KEY env variable
        """
        self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
        if not self.api_key:
            raise ValueError("OpenRouter API key is required. Set OPENROUTER_API_KEY environment variable or pass api_key parameter.")

        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.model = None  # To be set by child classes

    def img_encode(self, img_path):
        """
        Encode image to base64 string

        Args:
            img_path (str): Path to the image file

        Returns:
            str: Base64 encoded image string with data URI prefix
        """
        with open(img_path, 'rb') as f:
            img_data = f.read()

        # Detect image type from extension
        ext = Path(img_path).suffix.lower()
        mime_type = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp'
        }.get(ext, 'image/jpeg')

        b64_string = base64.b64encode(img_data).decode('utf-8')
        return f"data:{mime_type};base64,{b64_string}"

    def predict(self, img_path, prompt="Extract all text from this image. Return only the text content.", output_dir='./output'):
        """
        Perform OCR prediction on image using vision-language model

        Args:
            img_path (str): Path to the input image
            prompt (str): Custom prompt for OCR task
            output_dir (str): Directory to save output results (default: './output')

        Returns:
            dict: OCR result containing text, image_path, output_dir, and raw_response
        """
        print(f"Starting OCR prediction with {self.model} on: {img_path}")

        # Encode image
        image_data = self.img_encode(img_path)

        # Prepare API request
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_data
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ]
        }

        # Make API request
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()

            print(f"OCR prediction completed")
            print(f"Response: {result}")

            # Extract text from response
            extracted_text = result['choices'][0]['message']['content']

            # Convert to standardized response format
            return self.convert_to_respformat(extracted_text, result, img_path, output_dir)

        except requests.exceptions.RequestException as e:
            print(f"Error calling OpenRouter API: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"Response content: {e.response.text}")
            raise

    def convert_to_respformat(self, text, raw_response, img_path, output_dir):
        """
        Convert OCR result to standardized response format

        Args:
            text (str): Extracted text from OCR
            raw_response (dict): Raw API response
            img_path (str): Path to the source image
            output_dir (str): Directory where results are saved

        Returns:
            dict: Formatted response with extracted text, image path, output directory, and raw response
        """
        # Save result if output_dir is specified
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

            # Save text result
            img_name = Path(img_path).stem
            text_file = Path(output_dir) / f"{img_name}_ocr.txt"
            with open(text_file, 'w', encoding='utf-8') as f:
                f.write(text)

            # Save full API response
            json_file = Path(output_dir) / f"{img_name}_response.json"
            import json
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(raw_response, f, indent=2, ensure_ascii=False)

            print(f"Results saved to {output_dir}")

        return {
            "text": text,
            "image_path": img_path,
            "output_dir": output_dir,
            "raw_response": raw_response
        }
