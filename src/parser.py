"""Input file parsers for flashcards."""

import csv
import json
from pathlib import Path
from typing import List

import yaml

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

            # Phase 5: Extract optional question number
            number = row.get("number", "").strip() or None

            flashcards.append(Flashcard(question=question, answer=answer, number=number))

    if not flashcards:
        raise ValueError("CSV file contains no flashcard data")

    return flashcards


def parse_json(file_path: str) -> List[Flashcard]:
    """
    Parse flashcards from a JSON file.

    Expected format:
    [
        {"question": "Q1", "answer": "A1"},
        {"question": "Q2", "answer": "A2"}
    ]

    Or:
    {
        "flashcards": [
            {"question": "Q1", "answer": "A1"},
            {"question": "Q2", "answer": "A2"}
        ]
    }

    Args:
        file_path: Path to the JSON file

    Returns:
        List of Flashcard objects

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the JSON format is invalid
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format: {e}")

    # Handle both array format and object with "flashcards" key
    if isinstance(data, dict):
        if "flashcards" in data:
            cards_data = data["flashcards"]
        else:
            raise ValueError("JSON object must contain 'flashcards' key")
    elif isinstance(data, list):
        cards_data = data
    else:
        raise ValueError("JSON must be an array or object with 'flashcards' key")

    if not cards_data:
        raise ValueError("JSON file contains no flashcard data")

    flashcards = []
    for i, card_data in enumerate(cards_data, start=1):
        if not isinstance(card_data, dict):
            raise ValueError(f"Card {i}: Expected object, got {type(card_data).__name__}")

        question = card_data.get("question", "").strip()
        answer = card_data.get("answer", "").strip()

        if not question or not answer:
            raise ValueError(f"Card {i}: Both question and answer must be non-empty")

        # Extract image paths if present
        question_image = card_data.get("question_image")
        answer_image = card_data.get("answer_image")

        # Phase 5: Extract optional question number
        number = card_data.get("number")

        metadata = {k: v for k, v in card_data.items()
                   if k not in ["question", "answer", "question_image", "answer_image", "number"]}
        flashcards.append(Flashcard(
            question=question,
            answer=answer,
            metadata=metadata,
            question_image=question_image,
            answer_image=answer_image,
            number=number,
        ))

    return flashcards


def parse_yaml(file_path: str) -> List[Flashcard]:
    """
    Parse flashcards from a YAML file.

    Expected format:
    - question: Q1
      answer: A1
    - question: Q2
      answer: A2

    Or:
    flashcards:
      - question: Q1
        answer: A1
      - question: Q2
        answer: A2

    Args:
        file_path: Path to the YAML file

    Returns:
        List of Flashcard objects

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the YAML format is invalid
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML format: {e}")

    if data is None:
        raise ValueError("YAML file is empty")

    # Handle both list format and dict with "flashcards" key
    if isinstance(data, dict):
        if "flashcards" in data:
            cards_data = data["flashcards"]
        else:
            raise ValueError("YAML object must contain 'flashcards' key")
    elif isinstance(data, list):
        cards_data = data
    else:
        raise ValueError("YAML must be a list or object with 'flashcards' key")

    if not cards_data:
        raise ValueError("YAML file contains no flashcard data")

    flashcards = []
    for i, card_data in enumerate(cards_data, start=1):
        if not isinstance(card_data, dict):
            raise ValueError(f"Card {i}: Expected object, got {type(card_data).__name__}")

        question = str(card_data.get("question", "")).strip()
        answer = str(card_data.get("answer", "")).strip()

        if not question or not answer:
            raise ValueError(f"Card {i}: Both question and answer must be non-empty")

        # Extract image paths if present
        question_image = card_data.get("question_image")
        answer_image = card_data.get("answer_image")

        # Phase 5: Extract optional question number
        number = card_data.get("number")

        metadata = {k: v for k, v in card_data.items()
                   if k not in ["question", "answer", "question_image", "answer_image", "number"]}
        flashcards.append(Flashcard(
            question=question,
            answer=answer,
            metadata=metadata,
            question_image=question_image,
            answer_image=answer_image,
            number=number,
        ))

    return flashcards


def parse_file(file_path: str) -> List[Flashcard]:
    """
    Parse flashcards from a file, auto-detecting format from extension.

    Supported formats: .csv, .json, .yaml, .yml

    Args:
        file_path: Path to the input file

    Returns:
        List of Flashcard objects

    Raises:
        ValueError: If the file format is not supported
        FileNotFoundError: If the file doesn't exist
    """
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        return parse_csv(file_path)
    elif suffix == ".json":
        return parse_json(file_path)
    elif suffix in [".yaml", ".yml"]:
        return parse_yaml(file_path)
    else:
        raise ValueError(f"Unsupported file format: {suffix}. Supported formats: .csv, .json, .yaml, .yml")
