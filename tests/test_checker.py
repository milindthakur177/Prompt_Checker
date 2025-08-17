import pytest
from prompt_checker.checker import (
    process_data,
    run_checks,
    process_file_or_folder,
)
import os

def test_process_data():
    assert process_data("hello world") == "PROCESSED: HELLO WORLD"
    assert process_data("  test ") == "PROCESSED: TEST"

class DummyUtils:
    def __init__(self):
        self.called = []

    def detect_sensitive_info(self, text):
        self.called.append("pii")

    def get_redundant_pairs(self, text):
        self.called.append("redundancy")

    def get_contradictions(self, text):
        self.called.append("contradiction")

    def check_prompt_completeness(self, text):
        self.called.append("suggestion")


@pytest.fixture
def patch_utils(monkeypatch):
    dummy = DummyUtils()
    monkeypatch.setattr("prompt_checker.checker.detect_sensitive_info", dummy.detect_sensitive_info)
    monkeypatch.setattr("prompt_checker.checker.get_redundant_pairs", dummy.get_redundant_pairs)
    monkeypatch.setattr("prompt_checker.checker.get_contradictions", dummy.get_contradictions)
    monkeypatch.setattr("prompt_checker.checker.check_prompt_completeness", dummy.check_prompt_completeness)
    return dummy

def test_run_checks_single_and_all(patch_utils):
    run_checks("Some text", {"pii"})
    assert "pii" in patch_utils.called

    patch_utils.called.clear()
    run_checks("Some text", {"redundancy"})
    assert "redundancy" in patch_utils.called

    patch_utils.called.clear()
    run_checks("Some text", {"contradiction"})
    assert "contradiction" in patch_utils.called

    patch_utils.called.clear()
    run_checks("Some text", {"suggestion"})
    assert "suggestion" in patch_utils.called

    patch_utils.called.clear()
    run_checks("Some text", {"all"})
    assert set(patch_utils.called) == {"pii", "redundancy", "contradiction", "suggestion"}

def test_process_file_or_folder(tmp_path, patch_utils):
    test_file = tmp_path / "test.txt"
    test_file.write_text("Write a summary.")

    process_file_or_folder(str(test_file), {"pii"})
    assert "pii" in patch_utils.called

    patch_utils.called.clear()

    folder = tmp_path / "folder"
    folder.mkdir()
    file1 = folder / "one.txt"
    file2 = folder / "two.txt"
    file1.write_text("Analyze data.")
    file2.write_text("Summarize results.")

    process_file_or_folder(str(folder), {"suggestion"})
    assert "suggestion" in patch_utils.called
