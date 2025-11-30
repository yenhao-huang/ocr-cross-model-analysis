#!/usr/bin/env python3
"""
OCR Main Script
Processes images using specified OCR model and saves results.
"""

import os
import yaml
from pathlib import Path
from dotenv import load_dotenv
# Load environment variables
load_dotenv()

# Get API key from environment
api_key = os.getenv("OPENROUTER_SECRETKEY") or os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print("Error: OPENROUTER_SECRETKEY or OPENROUTER_API_KEY environment variable not set")
    exit(0)

from lib.gemini_ocr import GeminiOCR
from lib.gpt4o_ocr import GPT4oOCR
from lib.gpt51_ocr import GPT51OCR
from lib.nvnemotron_ocr import NVnemotronOCR
from lib.qwen_ocr import QwenOCR


def load_config(config_path="config.yml"):
    """Load configuration from YAML file."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def load_images_from_dir(directory, extensions=None):
    """
    Load all image files from a directory.

    Args:
        directory (str): Path to directory containing images
        extensions (list): List of image extensions to include (default: ['.png', '.jpg', '.jpeg', '.gif', '.webp'])

    Returns:
        list: List of image file paths
    """
    if extensions is None:
        extensions = ['.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.tiff']

    directory = Path(directory)
    if not directory.exists():
        print(f"Warning: Directory not found: {directory}")
        return []

    image_files = []
    for ext in extensions:
        # Find all files with this extension (case-insensitive)
        image_files.extend(directory.glob(f"*{ext}"))
        image_files.extend(directory.glob(f"*{ext.upper()}"))

    # Remove duplicates and sort
    image_files = sorted(set(image_files))

    print(f"Found {len(image_files)} image(s) in {directory}")
    return [str(f) for f in image_files]


def init_ocr_model(model_name):
    """
    Initialize OCR model based on model name.

    Args:
        model_name (str): Name of the model (gemini, gpt4o, gpt51, nvnemotron, qwen)

    Returns:
        BaseOCR: Initialized OCR model instance
    """
    model_map = {
        'gemini': GeminiOCR,
        'gpt4o': GPT4oOCR,
        'gpt51': GPT51OCR,
        'nvnemotron': NVnemotronOCR,
        'qwen': QwenOCR
    }

    model_class = model_map.get(model_name.lower())
    if not model_class:
        raise ValueError(f"Unsupported model: {model_name}. Choose from: {', '.join(model_map.keys())}")

    return model_class(api_key=api_key)


def process_image(ocr, image_path, model_name, output_format='txt', prompt=None):
    """
    Process a single image with OCR and save results.

    Args:
        ocr: OCR model instance
        image_path (str): Path to input image
        model_name (str): Name of the OCR model
        output_format (str): Output file extension
        prompt (str): Custom OCR prompt
    """
    image_path = Path(image_path)

    # Check if image exists
    if not image_path.exists():
        print(f"Warning: Image not found: {image_path}")
        return

    # Get original image filename without extension
    original_suffix = image_path.stem

    # Create output directory: results/{model_name}/
    output_dir = Path('results') / model_name
    output_dir.mkdir(parents=True, exist_ok=True)

    # Perform OCR with custom output directory
    print(f"\nProcessing: {image_path}")

    if prompt:
        result = ocr.predict(str(image_path), prompt=prompt, output_dir=str(output_dir))
    else:
        result = ocr.predict(str(image_path), output_dir=str(output_dir))

    # Rename output files to match desired format: {original_suffix}.{ext}
    # The predict method saves files as {img_name}_ocr.txt and {img_name}_response.json
    # We need to rename them

    ocr_txt_file = output_dir / f"{original_suffix}_ocr.txt"
    response_json_file = output_dir / f"{original_suffix}_response.json"

    # Rename to desired format
    final_txt_file = output_dir / f"{original_suffix}.{output_format}"

    if ocr_txt_file.exists():
        ocr_txt_file.rename(final_txt_file)
        print(f"Saved text result to: {final_txt_file}")

    # Keep JSON response with same naming convention
    if response_json_file.exists():
        final_json_file = output_dir / f"{original_suffix}.json"
        response_json_file.rename(final_json_file)
        print(f"Saved JSON response to: {final_json_file}")


def main():
    """Main function to run OCR processing."""
    # Load configuration
    config = load_config()
    model_name = config['model_name']
    images = config['images']
    output_format = config.get('output_format', 'txt')
    prompt = config.get('prompt')

    print(f"=" * 60)
    print(f"OCR Processing with {model_name.upper()}")
    print(f"=" * 60)

    # Expand directories in images list
    expanded_images = []
    for item in images:
        item_path = Path(item)
        if item_path.is_dir():
            # Load all images from directory
            expanded_images.extend(load_images_from_dir(item))
        else:
            # Add single file
            expanded_images.append(item)

    if not expanded_images:
        print("No images to process!")
        return

    print(f"\nTotal images to process: {len(expanded_images)}")

    # Initialize OCR model
    print(f"Initializing OCR model: {model_name}")
    ocr = init_ocr_model(model_name)

    # Process each image
    for idx, image_path in enumerate(expanded_images, 1):
        try:
            print(f"\n[{idx}/{len(expanded_images)}]")
            process_image(ocr, image_path, model_name, output_format, prompt)
        except Exception as e:
            print(f"Error processing {image_path}: {e}")

    print(f"\n{'=' * 60}")
    print("All images processed!")
    print(f"Results saved to: results/{model_name}/")
    print(f"=" * 60)


if __name__ == "__main__":
    main()
