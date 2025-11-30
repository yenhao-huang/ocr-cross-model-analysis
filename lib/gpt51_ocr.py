from .base_ocr import BaseOCR


class GPT51OCR(BaseOCR):
    """
    GPT-5.1 OCR wrapper class using OpenRouter API
    Provides OCR functionality through OpenAI GPT-5.1 model
    """

    def __init__(self, api_key=None):
        """
        Initialize GPT-5.1 OCR with OpenRouter API

        Args:
            api_key (str): OpenRouter API key. If None, will look for OPENROUTER_API_KEY env variable
        """
        super().__init__(api_key)
        self.model = "openai/gpt-5.1"
