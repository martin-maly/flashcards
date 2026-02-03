"""Integration tests for end-to-end workflows."""

import tempfile
from pathlib import Path

import pytest

from src.config import PrintConfig
from src.parser import parse_file
from src.generator import generate_pdf
from src.templates import apply_template


def test_csv_to_pdf_workflow():
    """Test complete workflow from CSV to PDF."""
    # Use existing sample CSV
    input_file = "examples/sample_flashcards.csv"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        # Parse
        flashcards = parse_file(input_file)
        assert len(flashcards) > 0

        # Configure
        config = PrintConfig(cards_per_page=4, show_borders=True)

        # Generate
        generate_pdf(flashcards, output_path, config)

        # Verify
        assert Path(output_path).exists()
        assert Path(output_path).stat().st_size > 1000
    finally:
        Path(output_path).unlink()


def test_json_to_pdf_workflow():
    """Test complete workflow from JSON to PDF."""
    input_file = "examples/sample_flashcards.json"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(cards_per_page=6, show_guides=True)
        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
        assert Path(output_path).stat().st_size > 1000
    finally:
        Path(output_path).unlink()


def test_yaml_to_pdf_workflow():
    """Test complete workflow from YAML to PDF."""
    input_file = "examples/sample_flashcards.yaml"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(cards_per_page=9)
        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
        assert Path(output_path).stat().st_size > 1000
    finally:
        Path(output_path).unlink()


def test_template_workflow():
    """Test workflow with template applied."""
    input_file = "examples/sample_flashcards.csv"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(cards_per_page=4)
        config = apply_template(config, "classic")

        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
        assert config.background_color is not None
    finally:
        Path(output_path).unlink()


def test_all_templates_workflow():
    """Test that all templates work end-to-end."""
    input_file = "examples/sample_flashcards.csv"
    flashcards = parse_file(input_file)

    templates = ["default", "classic", "modern", "high-contrast",
                 "pastel-blue", "pastel-green", "pastel-yellow", "dark"]

    for template_name in templates:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name

        try:
            config = PrintConfig(cards_per_page=4)
            config = apply_template(config, template_name)
            generate_pdf(flashcards, output_path, config)

            assert Path(output_path).exists()
            assert Path(output_path).stat().st_size > 1000
        finally:
            Path(output_path).unlink()


def test_all_layouts_workflow():
    """Test all card layout options."""
    input_file = "examples/sample_flashcards.csv"
    flashcards = parse_file(input_file)

    for cards_per_page in [2, 4, 6, 8, 9]:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name

        try:
            config = PrintConfig(cards_per_page=cards_per_page)
            generate_pdf(flashcards, output_path, config)

            assert Path(output_path).exists()
        finally:
            Path(output_path).unlink()


def test_landscape_orientation_workflow():
    """Test landscape orientation."""
    input_file = "examples/sample_flashcards.csv"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(
            cards_per_page=6,
            orientation="landscape"
        )
        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
    finally:
        Path(output_path).unlink()


def test_letter_paper_workflow():
    """Test Letter size paper."""
    input_file = "examples/sample_flashcards.csv"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(paper_size="letter", cards_per_page=4)
        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
    finally:
        Path(output_path).unlink()


def test_auto_scaling_with_long_text():
    """Test auto-scaling with very long text."""
    import csv
    import tempfile

    # Create temp CSV with long text
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        long_text = "This is a very long text " * 50
        writer.writerow([long_text, long_text])
        csv_path = f.name

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        pdf_path = f.name

    try:
        flashcards = parse_file(csv_path)
        config = PrintConfig(auto_scale_font=True, min_font_size=6)
        generate_pdf(flashcards, pdf_path, config)

        assert Path(pdf_path).exists()
    finally:
        Path(csv_path).unlink()
        Path(pdf_path).unlink()


def test_full_featured_workflow():
    """Test workflow with all features enabled."""
    input_file = "examples/sample_flashcards.json"

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        output_path = f.name

    try:
        flashcards = parse_file(input_file)
        config = PrintConfig(
            paper_size="a4",
            cards_per_page=6,
            orientation="portrait",
            font_size=14,
            show_borders=True,
            show_guides=True,
            auto_scale_font=True,
            min_font_size=8,
        )
        config = apply_template(config, "modern")

        generate_pdf(flashcards, output_path, config)

        assert Path(output_path).exists()
        assert Path(output_path).stat().st_size > 1000
    finally:
        Path(output_path).unlink()


def test_minimal_workflow():
    """Test minimal configuration workflow."""
    import csv
    import tempfile

    # Create minimal CSV
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["question", "answer"])
        writer.writerow(["Q1", "A1"])
        csv_path = f.name

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        pdf_path = f.name

    try:
        flashcards = parse_file(csv_path)
        config = PrintConfig()  # All defaults
        generate_pdf(flashcards, pdf_path, config)

        assert Path(pdf_path).exists()
    finally:
        Path(csv_path).unlink()
        Path(pdf_path).unlink()
