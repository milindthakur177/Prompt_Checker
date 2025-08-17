import re
import warnings

warnings.filterwarnings("ignore")


def check_prompt_completeness(prompt: str):
    """
    Checks for completeness of a prompt by verifying presence of required sections.

    Args:
        prompt (str): The prompt text to evaluate.

    Prints:
        Issues and suggestions to improve prompt completeness.
    """
    required_sections = {
        "Task": r"(write|generate|create|explain|summarize|analyze|design|produce|compose|draft|construct|build|develop|devise|document|prepare|formulate|describe|make|present|craft|synthesize|answer|respond)",
        "Success Criteria": r"(success|criteria|goal|objective|outcome|target|must include|key elements|output|deliverable|expected|required|essential|should include|should result|to achieve|to accomplish|ensure that|include the following|your response must|mandatory|complete if|scoring|evaluation)",
        "Examples": r"(example|for instance|such as|e\.g\.|i\.e\.|sample|case study|demo|demonstration|illustration|e\\.g\\.|for example|like|use case|exemplar|provided below|consider this|scenario)",
        "Reasoning": r"(chain of thought|cot|tree of thought|tot|step by step|rationale|reasoning process|why|explain your reasoning|explain why|explanation for|thought process|logic|justify|justification|show how|walk through|show steps|lay out|explain each step|rationalization|elaborate)"
    }

    issues = []
    suggestions = []

    for section, pattern in required_sections.items():
        if not re.search(pattern, prompt, re.IGNORECASE):
            issues.append(f"Missing required section: {section}.")
            if section == "Task":
                suggestions.append("Add an explicit task, e.g., 'Write a detailed guide...'")
            elif section == "Success Criteria":
                suggestions.append("Specify success criteria, e.g., 'The answer must include...'")
            elif section == "Examples":
                suggestions.append("Provide one or more examples to clarify expectations.")
            elif section == "Reasoning":
                suggestions.append("Encourage reasoning, e.g., 'Think step by step (CoT/TOT)'.")

    if len(prompt.split()) < 15:
        issues.append("Prompt may be too short to provide enough context.")
        suggestions.append("Expand the prompt with additional details and context.")

    if issues:
        print("Issues")
        for issue in issues:
            print(issue)

    if suggestions:
        print("\nSuggestions")
        for suggestion in suggestions:
            print(suggestion)
