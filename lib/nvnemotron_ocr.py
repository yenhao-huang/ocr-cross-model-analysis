from .base_ocr import BaseOCR


class NVnemotronOCR(BaseOCR):
    """
    NVIDIA Nemotron Nano OCR wrapper class using OpenRouter API
    Provides OCR functionality through nvidia/nemotron-nano-12b-v2-vl model
    """

    def __init__(self, api_key=None):
        """
        Initialize NVIDIA Nemotron OCR with OpenRouter API

        Args:
            api_key (str): OpenRouter API key. If None, will look for OPENROUTER_API_KEY env variable
        """
        super().__init__(api_key)
        self.model = "nvidia/nemotron-nano-12b-v2-vl:free"
