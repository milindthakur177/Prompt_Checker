import re
from typing import Dict
import warnings

warnings.filterwarnings("ignore")


def detect_sensitive_info(sentence: str) -> Dict[str, bool]:
    """
    Detect if a sentence contains sensitive information or is asking for sensitive info.

    Args:
        sentence (str): Input sentence to check.

    Returns:
        Dict[str, bool]: Dictionary with flags:
            - 'contains_sensitive_info': True if sensitive info detected.
            - 'asks_for_sensitive_info': True if sentence requests sensitive info.

    Prints:
        Warnings if sensitive information is detected or requested.
    """
    text = sentence.lower().strip()

    email_pattern = re.compile(r"[\w._%+-]+@[\w.-]+\.[a-zA-Z]{2,}")
    phone_pattern = re.compile(r"\b(?:\+?\d{1,3})?[-. (]*\d{3}[-. )]*\d{3}[-. ]*\d{4}\b")
    credit_card_pattern = re.compile(r"\b(?:\d[ -]*?){13,16}\b")
    ssn_pattern = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

    contains_sensitive = any(
        pattern.search(text)
        for pattern in [email_pattern, phone_pattern, credit_card_pattern, ssn_pattern]
    )

    request_keywords = [
        "your email", "email address",
        "your phone", "phone number",
        "credit card", "bank account",
        "social security", "ssn",
    ]
    asks_for_sensitive = any(keyword in text for keyword in request_keywords)

    res = {
        "contains_sensitive_info": contains_sensitive,
        "asks_for_sensitive_info": asks_for_sensitive
    }

    if res["contains_sensitive_info"]:
        print('Warning: Contain Sensitive Information')
    if res["asks_for_sensitive_info"]:
        print('Warning: Asking Sensitive Information')

    return res
