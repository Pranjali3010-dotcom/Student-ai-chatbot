import re

def preprocess_text(text):
    """
    Basic NLP preprocessing:
    - Convert text to lowercase
    - Remove URLs
    - Remove punctuation/special characters
    - Remove extra whitespace
    """

    text = str(text).lower()

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)

    # Keep letters, numbers and spaces
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text