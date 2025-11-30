from .base_ocr import BaseOCR


class QwenOCR(BaseOCR):
    """
    Qwen3 VL OCR wrapper class using OpenRouter API
    Provides OCR functionality through Qwen3-VL-235B model
    """

    def __init__(self, api_key=None):
        """
        Initialize Qwen OCR with OpenRouter API

        Args:
            api_key (str): OpenRouter API key. If None, will look for OPENROUTER_API_KEY env variable
        """
        super().__init__(api_key)
        self.model = "qwen/qwen3-vl-235b-a22b-instruct"
