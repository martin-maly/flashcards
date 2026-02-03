"""Input file parsers for flashcards."""

import csv
from pathlib import Path
from typing import List

from src.config import Flashcard


def parse_csv(file_path: str) -> List[Flashcard]:
    """
    Parse flashcards from a CSV file.

    Expected format:
    - First row: headers (question, answer)
    - Following rows: flashcard data

    Args:
        file_path: Path to the CSV file

    Returns:
        List of Flashcard objects

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the CSV format is invalid
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    flashcards = []

    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        # Validate headers
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no headers")

        required_fields = {"question", "answer"}
        headers = set(reader.fieldnames)

        if not required_fields.issubset(headers):
            missing = required_fields - headers
            raise ValueError(f"CSV file missing required columns: {missing}")

        # Parse rows
        for row_num, row in enumerate(reader, start=2):
            question = row.get("question", "").strip()
            answer = row.get("answer", "").strip()

            if not question or not answer:
                raise ValueError(f"Row {row_num}: Both question and answer must be non-empty")

            flashcards.append(Flashcard(question=question, answer=answer))

    if not flashcards:
        raise ValueError("CSV file contains no flashcard data")

    return flashcards
