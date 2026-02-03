"""Tests for JSON parser functionality."""

import json
import tempfile
from pathlib import Path

import pytest

from src.config import Flashcard
from src.parser import parse_json, parse_file


def test_parse_json_array_format():
    """Test parsing JSON array format."""
    data = [
        {"question": "Q1", "answer": "A1"},
        {"question": "Q2", "answer": "A2"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_json(temp_path)
        assert len(flashcards) == 2
        assert flashcards[0].question == "Q1"
        assert flashcards[0].answer == "A1"
        assert flashcards[1].question == "Q2"
        assert flashcards[1].answer == "A2"
    finally:
        Path(temp_path).unlink()


def test_parse_json_object_format():
    """Test parsing JSON object format with 'flashcards' key."""
    data = {
        "flashcards": [
            {"question": "Q1", "answer": "A1"},
            {"question": "Q2", "answer": "A2"},
        ]
    }

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_json(temp_path)
        assert len(flashcards) == 2
        assert flashcards[0].question == "Q1"
        assert flashcards[1].question == "Q2"
    finally:
        Path(temp_path).unlink()


def test_parse_json_with_metadata():
    """Test that extra fields are stored as metadata."""
    data = [
        {"question": "Q1", "answer": "A1", "category": "math", "difficulty": "easy"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_json(temp_path)
        assert len(flashcards) == 1
        assert flashcards[0].metadata["category"] == "math"
        assert flashcards[0].metadata["difficulty"] == "easy"
    finally:
        Path(temp_path).unlink()


def test_parse_json_missing_file():
    """Test parsing non-existent JSON file."""
    with pytest.raises(FileNotFoundError):
        parse_json("/nonexistent/file.json")


def test_parse_json_invalid_format():
    """Test parsing invalid JSON."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("{invalid json")
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Invalid JSON format"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_object_without_flashcards_key():
    """Test parsing JSON object without 'flashcards' key."""
    data = {"cards": [{"question": "Q1", "answer": "A1"}]}

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="flashcards"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_empty_array():
    """Test parsing empty JSON array."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump([], f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="contains no flashcard data"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_invalid_card_type():
    """Test parsing JSON with non-object cards."""
    data = ["string", "another string"]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Expected object"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_missing_question():
    """Test parsing JSON with missing question."""
    data = [{"answer": "A1"}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="must be non-empty"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_empty_answer():
    """Test parsing JSON with empty answer."""
    data = [{"question": "Q1", "answer": ""}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="must be non-empty"):
            parse_json(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_json_whitespace_trimming():
    """Test that whitespace is trimmed."""
    data = [{"question": "  Q1  ", "answer": "  A1  "}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_json(temp_path)
        assert flashcards[0].question == "Q1"
        assert flashcards[0].answer == "A1"
    finally:
        Path(temp_path).unlink()


def test_parse_file_json():
    """Test auto-detection of JSON format."""
    data = [{"question": "Q1", "answer": "A1"}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_file(temp_path)
        assert len(flashcards) == 1
        assert flashcards[0].question == "Q1"
    finally:
        Path(temp_path).unlink()


def test_parse_json_utf8():
    """Test parsing UTF-8 characters in JSON."""
    data = [
        {"question": "What is こんにちは?", "answer": "Hello"},
        {"question": "¿Cómo estás?", "answer": "How are you?"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
        temp_path = f.name

    try:
        flashcards = parse_json(temp_path)
        assert "こんにちは" in flashcards[0].question
        assert "Cómo" in flashcards[1].question
    finally:
        Path(temp_path).unlink()
