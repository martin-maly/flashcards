"""Tests for Phase 5 features: question numbers."""

import csv
import json
import tempfile
from pathlib import Path

import pytest
import yaml

from src.config import Flashcard, PrintConfig
from src.generator import generate_pdf
from src.parser import parse_csv, parse_json, parse_yaml, parse_file


class TestFlashcardNumber:
    """Tests for Flashcard number field."""

    def test_flashcard_with_number(self):
        """Test Flashcard with number field."""
        card = Flashcard(question="Q", answer="A", number="42")
        assert card.number == "42"

    def test_flashcard_without_number(self):
        """Test Flashcard without number field."""
        card = Flashcard(question="Q", answer="A")
        assert card.number is None

    def test_flashcard_number_int_conversion(self):
        """Test that integer numbers are converted to strings."""
        card = Flashcard(question="Q", answer="A", number=42)
        assert card.number == "42"
        assert isinstance(card.number, str)

    def test_flashcard_number_string(self):
        """Test that string numbers are preserved."""
        card = Flashcard(question="Q", answer="A", number="Q1")
        assert card.number == "Q1"


class TestCSVParserNumber:
    """Tests for CSV parser with number field."""

    def test_parse_csv_with_number(self):
        """Test parsing CSV with number column."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["number", "question", "answer"])
            writer.writerow(["1", "Q1", "A1"])
            writer.writerow(["2", "Q2", "A2"])
            temp_path = f.name

        try:
            flashcards = parse_csv(temp_path)
            assert len(flashcards) == 2
            assert flashcards[0].number == "1"
            assert flashcards[1].number == "2"
        finally:
            Path(temp_path).unlink()

    def test_parse_csv_without_number(self):
        """Test parsing CSV without number column."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["question", "answer"])
            writer.writerow(["Q1", "A1"])
            temp_path = f.name

        try:
            flashcards = parse_csv(temp_path)
            assert len(flashcards) == 1
            assert flashcards[0].number is None
        finally:
            Path(temp_path).unlink()

    def test_parse_csv_with_empty_number(self):
        """Test parsing CSV with empty number values."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["number", "question", "answer"])
            writer.writerow(["", "Q1", "A1"])
            writer.writerow(["2", "Q2", "A2"])
            temp_path = f.name

        try:
            flashcards = parse_csv(temp_path)
            assert flashcards[0].number is None
            assert flashcards[1].number == "2"
        finally:
            Path(temp_path).unlink()


class TestJSONParserNumber:
    """Tests for JSON parser with number field."""

    def test_parse_json_with_number(self):
        """Test parsing JSON with number field."""
        data = [
            {"number": 1, "question": "Q1", "answer": "A1"},
            {"number": 2, "question": "Q2", "answer": "A2"},
        ]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_json(temp_path)
            assert flashcards[0].number == "1"
            assert flashcards[1].number == "2"
        finally:
            Path(temp_path).unlink()

    def test_parse_json_with_string_number(self):
        """Test parsing JSON with string number field."""
        data = [{"number": "Q1", "question": "Question", "answer": "Answer"}]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_json(temp_path)
            assert flashcards[0].number == "Q1"
        finally:
            Path(temp_path).unlink()

    def test_parse_json_without_number(self):
        """Test parsing JSON without number field."""
        data = [{"question": "Q1", "answer": "A1"}]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_json(temp_path)
            assert flashcards[0].number is None
        finally:
            Path(temp_path).unlink()

    def test_parse_json_number_not_in_metadata(self):
        """Test that number field is not included in metadata."""
        data = [{"number": 1, "question": "Q", "answer": "A", "category": "test"}]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_json(temp_path)
            assert "number" not in flashcards[0].metadata
            assert flashcards[0].metadata["category"] == "test"
        finally:
            Path(temp_path).unlink()


class TestYAMLParserNumber:
    """Tests for YAML parser with number field."""

    def test_parse_yaml_with_number(self):
        """Test parsing YAML with number field."""
        data = [
            {"number": 1, "question": "Q1", "answer": "A1"},
            {"number": 2, "question": "Q2", "answer": "A2"},
        ]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            yaml.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_yaml(temp_path)
            assert flashcards[0].number == "1"
            assert flashcards[1].number == "2"
        finally:
            Path(temp_path).unlink()

    def test_parse_yaml_without_number(self):
        """Test parsing YAML without number field."""
        data = [{"question": "Q1", "answer": "A1"}]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            yaml.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_yaml(temp_path)
            assert flashcards[0].number is None
        finally:
            Path(temp_path).unlink()

    def test_parse_yaml_number_not_in_metadata(self):
        """Test that number field is not included in metadata."""
        data = [{"number": 1, "question": "Q", "answer": "A", "category": "test"}]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            yaml.dump(data, f)
            temp_path = f.name

        try:
            flashcards = parse_yaml(temp_path)
            assert "number" not in flashcards[0].metadata
            assert flashcards[0].metadata["category"] == "test"
        finally:
            Path(temp_path).unlink()


class TestPDFGeneratorNumber:
    """Tests for PDF generator with number field."""

    def test_generate_pdf_with_numbers(self):
        """Test PDF generation with card numbers."""
        flashcards = [
            Flashcard(question="Q1", answer="A1", number="1"),
            Flashcard(question="Q2", answer="A2", number="2"),
        ]
        config = PrintConfig()

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            temp_path = f.name

        try:
            generate_pdf(flashcards, temp_path, config)
            assert Path(temp_path).exists()
            assert Path(temp_path).stat().st_size > 0
        finally:
            Path(temp_path).unlink()

    def test_generate_pdf_without_numbers(self):
        """Test PDF generation without card numbers."""
        flashcards = [
            Flashcard(question="Q1", answer="A1"),
            Flashcard(question="Q2", answer="A2"),
        ]
        config = PrintConfig()

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            temp_path = f.name

        try:
            generate_pdf(flashcards, temp_path, config)
            assert Path(temp_path).exists()
            assert Path(temp_path).stat().st_size > 0
        finally:
            Path(temp_path).unlink()

    def test_generate_pdf_mixed_numbers(self):
        """Test PDF generation with some cards having numbers and others not."""
        flashcards = [
            Flashcard(question="Q1", answer="A1", number="1"),
            Flashcard(question="Q2", answer="A2"),  # No number
            Flashcard(question="Q3", answer="A3", number="3"),
        ]
        config = PrintConfig()

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            temp_path = f.name

        try:
            generate_pdf(flashcards, temp_path, config)
            assert Path(temp_path).exists()
            assert Path(temp_path).stat().st_size > 0
        finally:
            Path(temp_path).unlink()

    def test_generate_pdf_with_string_numbers(self):
        """Test PDF generation with string numbers like 'Q1', 'A.1'."""
        flashcards = [
            Flashcard(question="Q1", answer="A1", number="Q1"),
            Flashcard(question="Q2", answer="A2", number="A.1"),
            Flashcard(question="Q3", answer="A3", number="1.a"),
        ]
        config = PrintConfig()

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            temp_path = f.name

        try:
            generate_pdf(flashcards, temp_path, config)
            assert Path(temp_path).exists()
        finally:
            Path(temp_path).unlink()


class TestIntegrationNumber:
    """Integration tests for number feature."""

    def test_json_to_pdf_with_numbers(self):
        """Test full workflow: JSON with numbers to PDF."""
        data = [
            {"number": 1, "question": "What is 2+2?", "answer": "4"},
            {"number": 2, "question": "What is 3+3?", "answer": "6"},
        ]

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f)
            json_path = f.name

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            pdf_path = f.name

        try:
            flashcards = parse_file(json_path)
            assert flashcards[0].number == "1"
            assert flashcards[1].number == "2"

            config = PrintConfig()
            generate_pdf(flashcards, pdf_path, config)

            assert Path(pdf_path).exists()
            assert Path(pdf_path).stat().st_size > 0
        finally:
            Path(json_path).unlink()
            Path(pdf_path).unlink()

    def test_csv_to_pdf_with_numbers(self):
        """Test full workflow: CSV with numbers to PDF."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["number", "question", "answer"])
            writer.writerow(["1", "Q1?", "A1"])
            writer.writerow(["2", "Q2?", "A2"])
            csv_path = f.name

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            pdf_path = f.name

        try:
            flashcards = parse_file(csv_path)
            assert flashcards[0].number == "1"
            assert flashcards[1].number == "2"

            config = PrintConfig()
            generate_pdf(flashcards, pdf_path, config)

            assert Path(pdf_path).exists()
        finally:
            Path(csv_path).unlink()
            Path(pdf_path).unlink()
