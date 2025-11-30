from .base_ocr import BaseOCR


class GeminiOCR(BaseOCR):
    """
    Gemini 3 Pro OCR wrapper class using OpenRouter API
    Provides OCR functionality through Google Gemini 3 Pro model
    """

    def __init__(self, api_key=None):
        """
        Initialize Gemini OCR with OpenRouter API

        Args:
            api_key (str): OpenRouter API key. If None, will look for OPENROUTER_API_KEY env variable
        """
        super().__init__(api_key)
        self.model = "google/gemini-3-pro-preview"
