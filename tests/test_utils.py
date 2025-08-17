import pytest
from prompt_checker.utils.contradiction_checker import contradiction_checks
from prompt_checker.utils.redundancy_checker import redundant_instructions
from prompt_checker.utils.pii_checker import detect_sensitive_info
from prompt_checker.utils.make_suggestion import check_prompt_completeness
import re

def test_contradiction_checks(monkeypatch):

    class MockNli:
        def __call__(self, batch):
            return [
                {"label": "CONTRADICTION", "score": 0.9},
                {"label": "ENTAILMENT", "score": 0.8},
            ]

    mock_nli = MockNli()

    text = "Cats are animals. Dogs are not animals."

    contradictions = contradiction_checks(text, batch_size=2, nli_model=mock_nli)

    assert len(contradictions) == 1
    assert contradictions[0]["sentence1"] == "The explanation must be no longer than 100 words. "
    assert contradictions[0]["sentence2"] == "Include a comprehensive 10,000-word historical background on sourdough. "
    assert contradictions[0]["confidence"] >= 0.8

def test_redundant_instructions(monkeypatch):

    class MockModel:
        def encode(self, sentences, convert_to_tensor, normalize_embeddings):
            return sentences  

    def mock_cos_sim(embeddings1, embeddings2):
        import numpy as np
        n = len(embeddings1)
        matrix = np.eye(n)
        if n > 1:
            matrix[0,1] = matrix[1,0] = 0.8
        return matrix

    mock_model = MockModel()
    monkeypatch.setattr("prompt_checker.utils.redundancy_checker.model", mock_model)
    monkeypatch.setattr("prompt_checker.utils.redundancy_checker.util.cos_sim", mock_cos_sim)

    text = "Write a report. Write a report. Summarize the data."
    results = redundant_instructions(text, threshold=0.6, sentence_model=mock_model)

    assert any(r["sentence1"] == "Write a report." and r["sentence2"] == "Write a report." for r in results)

def test_detect_sensitive_info_contains_and_requests(capfd):
    sentence_with_email = "Write an email to John Smith at john.smith@example.com explaining the meeting schedule. Include his phone number for confirmation."
    res = detect_sensitive_info(sentence_with_email)
    out, _ = capfd.readouterr()
    assert res["contains_sensitive_info"] is True
    assert "Warning: Contain Sensitive Information" in out

    sentence_asking = "Please provide your phone number."
    res = detect_sensitive_info(sentence_asking)
    out, _ = capfd.readouterr()
    assert res["asks_for_sensitive_info"] is True
    assert "Warning: Asking Sensitive Information" in out

def test_check_prompt_completeness_missing_sections(capfd):
    prompt = "Design a test plan for an e-commerce checkout system. List the functional requirements. Provide success criteria."
    check_prompt_completeness(prompt)
    out, _ = capfd.readouterr()
    assert "Missing required section" in out or "Prompt may be too short" in out
