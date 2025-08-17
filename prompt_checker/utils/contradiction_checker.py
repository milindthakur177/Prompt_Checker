import re
import warnings
import logging
import os
import pytest

from transformers import pipeline

warnings.filterwarnings("ignore")
os.environ["TOKENIZERS_PARALLELISM"] = "false"
logging.getLogger("transformers").setLevel(logging.ERROR)

# For testing, allow nli pipeline to be overridden (e.g., with a mock)
nli = pipeline("text-classification", model="roberta-large-mnli", device=0)


def simple_sent_tokenize(text: str):
    """
    Tokenize input text into a list of sentences.

    Args:
        text (str): Input paragraph or text.

    Returns:
        list[str]: List of sentence strings.
    """
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s for s in sentences if s]


def contradiction_checks(paragraph: str, batch_size: int = 32, nli_model=nli):
    """
    Detect contradictions between sentence pairs in the paragraph using batched NLI model inference.

    Args:
        paragraph (str): Input text paragraph.
        batch_size (int): Batch size for model inference.
        nli_model: Transformers pipeline model to use (optional, for testing).

    Returns:
        list[dict]: List of contradictions with sentence pairs and confidence.
    """
    sentences = simple_sent_tokenize(paragraph)
    pairs = []
    indices = []

    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            pairs.append(f"{sentences[i]} </s></s> {sentences[j]}")
            indices.append((i, j))

    contradictions = []

    for k in range(0, len(pairs), batch_size):
        batch = pairs[k : k + batch_size]
        results = nli_model(batch)
        for idx, result in enumerate(results):
            if result["label"] == "CONTRADICTION":
                i, j = indices[k + idx]
                contradictions.append(
                    {
                        "sentence1": sentences[i],
                        "sentence2": sentences[j],
                        "confidence": result["score"],
                    }
                )
    return contradictions


def get_contradictions(paragraph, nli_model=nli):
    """
    Print detected contradictions in the paragraph.

    Args:
        paragraph (str): Input text paragraph.
        nli_model: Transformers pipeline model to use (optional, for testing).
    """
    results = contradiction_checks(paragraph, nli_model=nli_model)
    for r in results:
        print(f"Contradiction: {r['sentence1']} <-> {r['sentence2']}")