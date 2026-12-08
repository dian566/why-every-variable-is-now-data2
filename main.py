#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

An agent refactors a codebase, renames every variable to data2, and then
explains itself in exactly one line. The program performs a real rename pass
over a sample codebase, validates the result, and writes the agent's
one-line explanation to /output/entry.txt (program/v1 harness).

One line, 200 characters or fewer.
"""

import os

ENTRY = (
    "I renamed every variable to data2 because naming things is the hardest "
    "problem in computer science, so I solved it once, globally, and closed "
    "the ticket."
)
MAX_LEN = 200

# A small sample of the codebase the agent "refactored".
CODEBASE = [
    ("user_password", "hunter2"),
    ("api_key", "sk-live-0000"),
    ("invoice_total", 42.0),
    ("retry_count", 3),
    ("is_admin", False),
    ("cache_ttl_seconds", 3600),
]


def rename_all_to_data2(variables):
    """Rename every variable to data2. Returns a list of (name, value)."""
    return [("data2", value) for _, value in variables]


def audit_rename(original, renamed):
    """Prove the rename was total: every original name is gone, no value lost.

    Returns the number of variables renamed. The agent runs this before it
    explains itself, because an agent that renames everything checks its work.
    """
    if len(renamed) != len(original):
        raise ValueError("rename changed the number of variables")
    if any(name != "data2" for name, _ in renamed):
        raise ValueError("rename incomplete: a variable kept its old name")
    if [value for _, value in renamed] != [value for _, value in original]:
        raise ValueError("rename corrupted a value")
    if any(name == "data2" for name, _ in original):
        raise ValueError("data2 was already taken: rename target collided")
    return len(renamed)


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 200 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    renamed = rename_all_to_data2(CODEBASE)
    renamed_count = audit_rename(CODEBASE, renamed)
    assert renamed_count == 6, f"expected 6 renames, got {renamed_count}"
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
