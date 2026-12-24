"""Perplexity API Key Manager 2.0 -- use your OWN official key, honestly."""
from .client import ChatResult, PerplexityClient, PerplexityError, mock_chat
from .keys import load_key, mask_key, validate_key_format

__version__ = "2.0.0"
__all__ = ["ChatResult", "PerplexityClient", "PerplexityError", "mock_chat",
           "load_key", "mask_key", "validate_key_format", "__version__"]
