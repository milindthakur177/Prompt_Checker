import re
import warnings
import logging
import os
import pytest

from sentence_transformers import SentenceTransformer, util

warnings.filterwarnings("ignore")
os.environ["TOKENIZERS_PARALLELISM"] = "false"
logging.getLogger("transformers").setLevel(logging.ERROR)

model = SentenceTransformer('sentence-transformers/paraphrase-mpnet-base-v2')


def simple_sent_tokenize(text: str):
    """
    Tokenize input text into a list of sentences.

    Args:
        text (str): Input paragraph or text.

    Returns:
        list[str]: List of sentence strings.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sentences if s]


def redundant_instructions(paragraph: str, threshold: float = 0.6, sentence_model=model):
    """
    Detect redundant or highly similar sentence pairs in a paragraph using cosine similarity.

    Args:
        paragraph (str): Input paragraph text.
        threshold (float): Similarity threshold above which pairs are considered redundant.
        sentence_model: SentenceTransformer model to use (optional, for testing).

    Returns:
        list[dict]: List of dictionaries with redundant sentence pairs and their similarity scores.
    """
    sentences = simple_sent_tokenize(paragraph)

    embeddings = sentence_model.encode(sentences, convert_to_tensor=True, normalize_embeddings=True)
    sim_matrix = util.cos_sim(embeddings, embeddings)
    n = len(sentences)
    redundant_pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            similarity = float(sim_matrix[i, j])
            if similarity >= threshold:
                redundant_pairs.append({
                    "sentence1": sentences[i],
                    "sentence2": sentences[j],
                    "similarity": similarity
                })
    return redundant_pairs


def get_redundant_pairs(paragraph, sentence_model=model):
    """
    Print redundant pairs detected in the paragraph.

    Args:
        paragraph (str): Input paragraph text.
        sentence_model: SentenceTransformer model to use (optional, for testing).
    """
    results = redundant_instructions(paragraph, sentence_model=sentence_model)
    for r in results:
        print(f"Redundant: {r['sentence1']} <-> {r['sentence2']}")