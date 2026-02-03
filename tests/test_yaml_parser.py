"""Tests for YAML parser functionality."""

import tempfile
from pathlib import Path

import pytest
import yaml

from src.config import Flashcard
from src.parser import parse_yaml, parse_file


def test_parse_yaml_list_format():
    """Test parsing YAML list format."""
    data = [
        {"question": "Q1", "answer": "A1"},
        {"question": "Q2", "answer": "A2"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert len(flashcards) == 2
        assert flashcards[0].question == "Q1"
        assert flashcards[0].answer == "A1"
        assert flashcards[1].question == "Q2"
        assert flashcards[1].answer == "A2"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_object_format():
    """Test parsing YAML object format with 'flashcards' key."""
    data = {
        "flashcards": [
            {"question": "Q1", "answer": "A1"},
            {"question": "Q2", "answer": "A2"},
        ]
    }

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert len(flashcards) == 2
        assert flashcards[0].question == "Q1"
        assert flashcards[1].question == "Q2"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_with_metadata():
    """Test that extra fields are stored as metadata."""
    data = [
        {"question": "Q1", "answer": "A1", "category": "math", "difficulty": "easy"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert len(flashcards) == 1
        assert flashcards[0].metadata["category"] == "math"
        assert flashcards[0].metadata["difficulty"] == "easy"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_missing_file():
    """Test parsing non-existent YAML file."""
    with pytest.raises(FileNotFoundError):
        parse_yaml("/nonexistent/file.yaml")


def test_parse_yaml_invalid_format():
    """Test parsing invalid YAML."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write(":\ninvalid: :\nyaml")
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Invalid YAML format"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_empty_file():
    """Test parsing empty YAML file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="empty"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_object_without_flashcards_key():
    """Test parsing YAML object without 'flashcards' key."""
    data = {"cards": [{"question": "Q1", "answer": "A1"}]}

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="flashcards"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_empty_list():
    """Test parsing empty YAML list."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump([], f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="contains no flashcard data"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_invalid_card_type():
    """Test parsing YAML with non-object cards."""
    data = ["string", "another string"]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Expected object"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_missing_question():
    """Test parsing YAML with missing question."""
    data = [{"answer": "A1"}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="must be non-empty"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_empty_answer():
    """Test parsing YAML with empty answer."""
    data = [{"question": "Q1", "answer": ""}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="must be non-empty"):
            parse_yaml(temp_path)
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_whitespace_trimming():
    """Test that whitespace is trimmed."""
    data = [{"question": "  Q1  ", "answer": "  A1  "}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert flashcards[0].question == "Q1"
        assert flashcards[0].answer == "A1"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_yml_extension():
    """Test parsing .yml extension."""
    data = [{"question": "Q1", "answer": "A1"}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_file(temp_path)
        assert len(flashcards) == 1
        assert flashcards[0].question == "Q1"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_numeric_values():
    """Test that numeric values are converted to strings."""
    data = [{"question": 123, "answer": 456}]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(data, f)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert flashcards[0].question == "123"
        assert flashcards[0].answer == "456"
    finally:
        Path(temp_path).unlink()


def test_parse_yaml_utf8():
    """Test parsing UTF-8 characters in YAML."""
    data = [
        {"question": "What is こんにちは?", "answer": "Hello"},
        {"question": "¿Cómo estás?", "answer": "How are you?"},
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False, encoding="utf-8") as f:
        yaml.dump(data, f, allow_unicode=True)
        temp_path = f.name

    try:
        flashcards = parse_yaml(temp_path)
        assert "こんにちは" in flashcards[0].question
        assert "Cómo" in flashcards[1].question
    finally:
        Path(temp_path).unlink()


def test_parse_file_unsupported_format():
    """Test that unsupported file formats raise an error."""
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Unsupported file format"):
            parse_file(temp_path)
    finally:
        Path(temp_path).unlink()
