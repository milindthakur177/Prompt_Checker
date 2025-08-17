# prompt_checker

A Python toolkit to automatically check text prompts for contradictions, redundancy, sensitive information (PII), and prompt completeness suggestions. Designed to improve AI prompt quality and ensure cleaner, clearer inputs for NLP models.

---

## Features

- **Contradiction Detection:** Identifies conflicting statements within text.
- **Redundancy Detection:** Finds repeated or highly similar instructions or sentences.
- **Sensitive Information Detection (PII):** Flags possible personally identifiable information.
- **Prompt Completeness Check:** Suggests improvements for prompt clarity, completeness, and structure.

---

## Installation

You can install the package locally via pip: 

pip install .


*(Make sure you're in the project root containing `setup.py` when running this.)*

---

## Usage

This package provides a command-line tool `checker` for easy prompt analysis.

### Command line usage

checker <check1> <check2> ... <path_to_file_or_folder>


Where `<check>` can be one or more of:

- `pii` — detect sensitive information
- `redundancy` — detect repeated instructions
- `contradiction` — detect conflicting statements
- `suggestion` — check prompt completeness and get suggestions
- `all` — run all checks

### Example

Run PII and redundancy checks on all `.txt` files in the `tests` folder:

checker pii redundancy prompt_checker/tests

or

checker pii redundancy prompt_checker/tests/<txtfile.txt>


---

### Testing

This project uses pytest for running unit tests and measures code coverage with pytest-cov.

Install required dependencies

pip install pytest-cov

Run the tests with coverage report:

pytest --cov=prompt_checker --cov-report=term-missing

---

### Report

All the reports will be saved inside reports folder

---

## Development

### Structure

- `prompt_checker/` — main package folder
  - `checker.py` — CLI entry and main processing logic
  - `utils/` — utility modules with the core checking functions
  - `tests/` — example input test files
- `tests/` — folder to test module using pytest
- `setup.py` — package installer configuration
- `README.md` — project documentation

---

## Requirements

- Python 3.7+
- `transformers`
- `sentence-transformers`
- `pytest`
- `pytest-cov`

These are automatically installed through `pip install .` if missing.

---

## Author

Milind Thakur

---

## Contact

For questions or contributions, please open an issue or pull request on the repository.

