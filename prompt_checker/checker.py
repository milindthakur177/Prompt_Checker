from .utils.contradiction_checker import get_contradictions
from .utils.redundancy_checker import get_redundant_pairs
from .utils.pii_checker import detect_sensitive_info
from .utils.make_suggestion import check_prompt_completeness

import sys
import os
import warnings

warnings.filterwarnings("ignore")

REPORTS_DIR = "reports"


def write_report(filename, content):
    os.makedirs(REPORTS_DIR, exist_ok=True)
    filepath = os.path.join(REPORTS_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"\nReport saved to: {filepath}")


def process_data(data_string):
    """
    Convert the input string to uppercase and add a prefix.

    Args:
        data_string (str): Input string to process.

    Returns:
        str: Processed string with 'PROCESSED:' prefix and uppercase content.
    """
    processed_string = f"PROCESSED: {data_string.upper().strip()}"
    return processed_string


def process_file_or_folder(path, checks):
    """
    Read text from a file or all '.txt' files in a folder, then run specified checks and save output.

    Args:
        path (str): Path to a file or directory.
        checks (list or set): List or set of check names to run.

    Returns:
        str: Full combined output from all processed files.
    """
    output_lines = []
    try:
        if os.path.isdir(path):
            for filename in os.listdir(path):
                if filename.endswith(".txt"):
                    full_path = os.path.join(path, filename)
                    with open(full_path, 'r', encoding='utf-8') as file:
                        lines = file.readlines()
                        paragraph = ' '.join(line.strip() for line in lines if line.strip())
                        output_lines.append(f"\nProcessing file: {filename}")
                        output = run_checks(paragraph, checks)
                        output_lines.append(output)
        else:
            with open(path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                paragraph = ' '.join(line.strip() for line in lines if line.strip())
                output = run_checks(paragraph, checks)
                output_lines.append(output)

    except FileNotFoundError:
        error_msg = f"Error: The file or folder '{path}' was not found. Check the path and name."
        print(error_msg)
        sys.exit(1)
    except Exception as err:
        error_msg = f"An error occurred: {err}"
        print(error_msg)
        sys.exit(1)

    return "\n".join(output_lines)


def run_checks(paragraph, checks):
    """
    Run selected checks on the given text paragraph and capture their output.

    Args:
        paragraph (str): Text to run checks on.
        checks (list or set): Names of checks to execute.

    Returns:
        str: Combined outputs from all selected checks.
    """
    import io
    import contextlib

    checks = {check.lower() for check in checks}
    output = io.StringIO()

    with contextlib.redirect_stdout(output):
        if 'pii' in checks:
            detect_sensitive_info(paragraph)
        if 'redundancy' in checks:
            get_redundant_pairs(paragraph)
        if 'contradiction' in checks:
            get_contradictions(paragraph)
        if 'suggestion' in checks:
            check_prompt_completeness(paragraph)
        if 'all' in checks:
            detect_sensitive_info(paragraph)
            get_redundant_pairs(paragraph)
            get_contradictions(paragraph)
            check_prompt_completeness(paragraph)

    return output.getvalue()


def main():
    """
    CLI entry point. Parses command-line arguments and runs specified checks.
    Generates a text report file with all output.
    """
    if len(sys.argv) < 3:
        print("Usage: checker <check1> <check2> ... <path_to_input_file_or_folder>")
        print("Example checks: pii redundancy contradiction suggestion all")
        sys.exit(1)

    checks = sys.argv[1:-1]
    path_to_process = sys.argv[-1]

    full_output = process_file_or_folder(path_to_process, checks)
    print(full_output)

    import datetime
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"report_{timestamp}.txt"
    write_report(filename, full_output)


if __name__ == "__main__":
    main()
