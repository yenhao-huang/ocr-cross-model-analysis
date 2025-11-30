# OCR Model Comparison

## Introduction

We benchmarked 5 leading vision-language models on real-world Chinese documents to evaluate their OCR performance across different scenarios — from structured forms to handwritten text.

## Models Tested

- **Gemini-3-pro**
- **GPT-5.1**
- **GPT-4o**
- **Qwen-3-VL**
- **Nemotron-12B-VL**

## Evaluation

### Price and Token Usage

| Model           | Price (×100) | Input → Output | Total Tokens |
| --------------- | ------------ | -------------- | ------------ |
| Gemini-3-pro    | $5.00        | 2329 → 4167    | **6496**     |
| GPT-5.1         | $1.52        | 1076 → 1384    | **2460**     |
| GPT-4o          | $0.649       | 1272 → 331     | **1603**     |
| Qwen3-VL        | $0.093       | 1418 → 333     | **1751**     |
| Nemotron-12B-VL | $0.00        | 2011 → 1183    | **3194**     |

### Accuracy

| Model        | Accuracy | Rank |
| ------------ | -------- | ---- |
| Gemini-3-pro | 94.4%    | 🥇   |
| Qwen3-VL     | 88.9%    | 🥈   |
| GPT-5.1      | 55.6%    | 🥉   |

## Usage

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your OpenRouter API key:
```bash
export OPENROUTER_SECRETKEY=your_api_key_here
```

### Run OCR Processing

Configure your OCR settings in `config.yml`:

```yaml
model_name: gemini  # Choose: gemini, gpt51, gpt4o, qwen, nvnemotron
images:
  - path/to/image.png
  - path/to/folder/  # Process all images in folder
output_format: txt
prompt: "Extract all text from this image"  # Optional custom prompt
```

Then run:
```bash
python main.py
```

Results will be saved to `results/{model_name}/`

### View Comparison UI

```bash
streamlit run ui/app.py
```

### Library Structure

Built on a flexible OCR abstraction layer:

- `lib/base_ocr.py` - Base class using OpenRouter API
- `lib/gemini_ocr.py` - Gemini-3-pro implementation
- `lib/gpt51_ocr.py` - GPT-5.1 implementation
- `lib/qwen_ocr.py` - Qwen-3-VL implementation
- Other model implementations...
