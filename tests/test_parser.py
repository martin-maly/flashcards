"""Tests for the parser module."""

import csv
import tempfile
from pathlib import Path

import pytest

from src.config import Flashcard
from src.parser import parse_csv


def test_parse_csv_valid():
    """Test parsing a valid CSV file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        writer.writerow(["What is 2+2?", "4"])
        writer.writerow(["What is the capital of France?", "Paris"])
        temp_path = f.name

    try:
        flashcards = parse_csv(temp_path)

        assert len(flashcards) == 2
        assert isinstance(flashcards[0], Flashcard)
        assert flashcards[0].question == "What is 2+2?"
        assert flashcards[0].answer == "4"
        assert flashcards[1].question == "What is the capital of France?"
        assert flashcards[1].answer == "Paris"
    finally:
        Path(temp_path).unlink()


def test_parse_csv_missing_file():
    """Test parsing a non-existent file."""
    with pytest.raises(FileNotFoundError):
        parse_csv("/nonexistent/file.csv")


def test_parse_csv_missing_headers():
    """Test parsing a CSV with wrong headers."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["q", "a"])
        writer.writerow(["What is 2+2?", "4"])
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="missing required columns"):
            parse_csv(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_csv_empty_file():
    """Test parsing an empty CSV file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="empty"):
            parse_csv(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_csv_no_data():
    """Test parsing a CSV with headers but no data."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="contains no flashcard data"):
            parse_csv(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_csv_empty_fields():
    """Test parsing a CSV with empty question or answer."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        writer.writerow(["What is 2+2?", ""])
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="must be non-empty"):
            parse_csv(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_csv_whitespace_trimming():
    """Test that whitespace is trimmed from questions and answers."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        writer.writerow(["  What is 2+2?  ", "  4  "])
        temp_path = f.name

    try:
        flashcards = parse_csv(temp_path)
        assert flashcards[0].question == "What is 2+2?"
        assert flashcards[0].answer == "4"
    finally:
        Path(temp_path).unlink()


def test_parse_csv_utf8():
    """Test parsing UTF-8 encoded text."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        writer.writerow(["What is こんにちは in English?", "Hello"])
        writer.writerow(["¿Cómo se dice 'goodbye' en español?", "Adiós"])
        temp_path = f.name

    try:
        flashcards = parse_csv(temp_path)
        assert len(flashcards) == 2
        assert "こんにちは" in flashcards[0].question
        assert "¿Cómo" in flashcards[1].question
        assert flashcards[1].answer == "Adiós"
    finally:
        Path(temp_path).unlink()
