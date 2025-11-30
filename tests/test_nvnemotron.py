import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to path to import NVnemotronOCR
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.nvnemotron_ocr import NVnemotronOCR


def test_nvnemotron_predict():
    """
    Test NVIDIA Nemotron OCR predict functionality
    """
    # Load environment variables
    load_dotenv()

    # Get API key from environment
    api_key = os.getenv("OPENROUTER_SECRETKEY") or os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        print("Error: OPENROUTER_SECRETKEY or OPENROUTER_API_KEY environment variable not set")
        return

    # Initialize OCR
    print("Initializing NVIDIA Nemotron OCR...")
    ocr = NVnemotronOCR(api_key=api_key)

    # Test image path
    test_image = "tests/testcase/test1.jpg"

    # Check if test image exists
    if not os.path.exists(test_image):
        print(f"Warning: Test image not found at {test_image}")
        return

    # Perform OCR prediction
    print(f"\nPerforming OCR on: {test_image}")

    prompt = """
你是一個 OCR 文字辨識系統專家。
請從圖片中提取所有可見文字，並用繁體中文輸出。

要求：
1. 請完整輸出所有文字，不要省略。
2. 不要臆測，不要生成不存在的文字。
3. 請保留原本的段落結構與換行。
4. 若圖片包含數字、日期、姓名、地址或法規名稱，請原樣保留。
5. 若是表格，請以純文字方式還原表格內容，每欄以 tab（\t）或空格分隔。
6. 若有無法辨識內容，請用「□」標示，不要自行補文字。
"""
    result = ocr.predict(
        img_path=test_image,
        prompt=prompt,
        output_dir="tests/results/nv_nemotron"
    )

    # Display results
    print("\n" + "="*50)
    print("OCR Results:")
    print("="*50)
    print(f"\nExtracted text:\n{result['text']}")
    print("\n" + "="*50)


if __name__ == "__main__":
    test_nvnemotron_predict()
