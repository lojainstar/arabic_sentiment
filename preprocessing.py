from typing import List
import re

def clean_text(text: str) -> str:
    """
    Clean Arabic text by removing punctuation and special characters.

    Args:
        text (str): Input text.

    Returns:
        str: Cleaned text.
    """
    text = re.sub(r'[^\w\s]', '', text)
    return text

def tokenize(text: str) -> List[str]:
    """
    Tokenize Arabic text into words.

    Args:
        text (str): Input text.

    Returns:
        List[str]: List of tokens.
    """
    return text.split()
