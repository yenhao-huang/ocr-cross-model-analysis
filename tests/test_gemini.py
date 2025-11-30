import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to path to import GeminiOCR
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib.gemini_ocr import GeminiOCR


def test_gemini_predict():
    """
    Test Gemini OCR predict functionality
    """
    # Load environment variables
    load_dotenv()

    # Get API key from environment
    api_key = os.getenv("OPENROUTER_SECRETKEY") or os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        print("Error: OPENROUTER_SECRETKEY or OPENROUTER_API_KEY environment variable not set")
        return

    # Initialize OCR
    print("Initializing Gemini OCR...")
    ocr = GeminiOCR(api_key=api_key)

    # Test image path - update this to your actual test image
    test_image = "tests/testcase/test1.jpg"

    # Check if test image exists
    if not os.path.exists(test_image):
        print(f"Warning: Test image not found at {test_image}")
        print("Please update the test_image path in the script")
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
        output_dir="tests/results/gemini"
    )

    # Display results
    print("\n" + "="*50)
    print("OCR Results:")
    print("="*50)
    print(f"\nExtracted text:\n{result['text']}")
    print(f"\nImage path: {result['image_path']}")
    print(f"Output directory: {result['output_dir']}")
    print("\n" + "="*50)

    # Optional: Display raw response info
    if 'raw_response' in result:
        usage = result['raw_response'].get('usage', {})
        print(f"\nAPI Usage:")
        print(f"  - Prompt tokens: {usage.get('prompt_tokens', 'N/A')}")
        print(f"  - Completion tokens: {usage.get('completion_tokens', 'N/A')}")
        print(f"  - Total tokens: {usage.get('total_tokens', 'N/A')}")


# Example usage
if __name__ == "__main__":
    test_gemini_predict()
