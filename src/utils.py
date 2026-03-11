import os
import re
import csv
import json
from difflib import SequenceMatcher


def read_json_from_output_folder(file_name: str) -> dict:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, '..', 'output', file_name)
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json_to_output_folder(file_name: str, data) -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, '..', 'output', file_name)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)


def read_csv_from_output_folder(file_name: str):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, '..', 'output', file_name)
    with open(file_path, "r", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
        return data


def save_csv_to_output_folder(file_name: str, data):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, '..', 'output', file_name)
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        if not data:
            return
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def get_profiles_batches(profiles: list, batch_size: int=40) -> list:
    profiles_batches = []
    for i in range(0, len(profiles), batch_size):
        profiles_batches.append(profiles[i:i+batch_size])
    return profiles_batches


def extract_emails(paragraph: str) -> list[str]:
    """
    Extract all valid email addresses from a paragraph.
    Returns empty list if none found.
    """

    if not isinstance(paragraph, str) or not paragraph:
        return []

    email_regex = re.compile(
        r"""
        (?<![a-zA-Z0-9._%+-])
        [a-zA-Z0-9._%+-]+
        @
        (?:[a-zA-Z0-9-]+\.)+
        [a-zA-Z]{2,}
        """,
        re.VERBOSE,
    )

    matches = email_regex.findall(paragraph)

    # Clean trailing punctuation safely
    cleaned = [
        email.rstrip(".,);:]>\"'")
        for email in matches
    ]

    # Remove duplicates while preserving order
    return list(dict.fromkeys(cleaned))


def name_email_similarity(full_name: str, email: str) -> float:
    """
    Compute similarity score (0.0–1.0) between a full name and an email address.

    The function compares:
    - Full normalized name
    - First + last combination
    - Individual name parts

    Returns:
        float: similarity score between 0.0 and 1.0
    """

    def _normalize(text: str) -> str:
        """Lowercase and remove non-alphanumeric characters."""
        return re.sub(r"[^a-z0-9]", "", text.lower())


    if not full_name or not email:
        return 0.0

    email_local = email.split("@")[0]
    email_clean = _normalize(email_local)

    name_parts = [
        _normalize(part) for part in full_name.split() if part.strip()
    ]

    if not name_parts:
        return 0.0

    full_joined = "".join(name_parts)

    scores = []

    # Compare full joined name
    scores.append(SequenceMatcher(None, full_joined, email_clean).ratio())

    # Compare first + last (if exists)
    if len(name_parts) >= 2:
        first_last = name_parts[0] + name_parts[-1]
        scores.append(SequenceMatcher(None, first_last, email_clean).ratio())

    # Compare individual parts
    for part in name_parts:
        scores.append(SequenceMatcher(None, part, email_clean).ratio())

    return sum(scores) / len(scores)
