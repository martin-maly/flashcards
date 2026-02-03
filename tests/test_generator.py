"""Tests for the generator module."""

import tempfile
from pathlib import Path

import pytest
from reportlab.pdfgen import canvas

from src.config import Flashcard, PrintConfig
from src.generator import generate_pdf, mm_to_points, draw_cutting_guides, draw_card_border
from src.layout import calculate_layout, CardGeometry


def test_mm_to_points():
    """Test millimeter to points conversion."""
    # 1mm should be approximately 2.83465 points
    assert abs(mm_to_points(1.0) - 2.83465) < 0.001
    assert mm_to_points(0) == 0
    assert mm_to_points(10.0) > 28


def test_generate_pdf_basic():
    """Test basic PDF generation."""
    flashcards = [
        Flashcard("Question 1", "Answer 1"),
        Flashcard("Question 2", "Answer 2"),
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4)
        generate_pdf(flashcards, temp_path, config)

        # Check that file was created
        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_empty_flashcards():
    """Test that empty flashcard list raises error."""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig()
        with pytest.raises(ValueError, match="empty"):
            generate_pdf([], temp_path, config)
    finally:
        if Path(temp_path).exists():
            Path(temp_path).unlink()


def test_generate_pdf_multiple_pages():
    """Test PDF generation with multiple pages."""
    # Create 10 flashcards (should need 3 pages with 4 cards per page)
    flashcards = [
        Flashcard(f"Question {i}", f"Answer {i}")
        for i in range(10)
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4)
        generate_pdf(flashcards, temp_path, config)

        # Check that file was created and has content
        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_borders():
    """Test PDF generation with borders enabled."""
    flashcards = [
        Flashcard("Question", "Answer"),
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4, show_borders=True)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_different_layouts():
    """Test PDF generation with different card layouts."""
    flashcards = [Flashcard(f"Q{i}", f"A{i}") for i in range(3)]

    for cards_per_page in [2, 4, 6, 8, 9]:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            temp_path = f.name

        try:
            config = PrintConfig(cards_per_page=cards_per_page)
            generate_pdf(flashcards, temp_path, config)

            assert Path(temp_path).exists()
            assert Path(temp_path).stat().st_size > 0
        finally:
            Path(temp_path).unlink()


def test_generate_pdf_long_text():
    """Test PDF generation with long text that needs wrapping."""
    flashcards = [
        Flashcard(
            "This is a very long question that should be wrapped across multiple lines in the card",
            "This is also a long answer that needs to be wrapped properly to fit within the card boundaries",
        ),
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_utf8():
    """Test PDF generation with UTF-8 characters."""
    flashcards = [
        Flashcard("What is こんにちは?", "Hello"),
        Flashcard("¿Qué es 'hello'?", "Hola"),
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_creates_directory():
    """Test that generate_pdf creates output directory if needed."""
    flashcards = [Flashcard("Q", "A")]

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "subdir" / "output.pdf"

        config = PrintConfig()
        generate_pdf(flashcards, str(output_path), config)

        assert output_path.exists()
        assert output_path.stat().st_size > 0


def test_generate_pdf_with_guides():
    """Test PDF generation with cutting guides enabled."""
    flashcards = [
        Flashcard("Question", "Answer"),
    ]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4, show_guides=True)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_borders_and_guides():
    """Test PDF generation with both borders and guides."""
    flashcards = [Flashcard(f"Q{i}", f"A{i}") for i in range(4)]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4, show_borders=True, show_guides=True)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_draw_cutting_guides():
    """Test that cutting guides can be drawn without errors."""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4)
        layout = calculate_layout(config)

        page_size = (mm_to_points(layout.page_width), mm_to_points(layout.page_height))
        c = canvas.Canvas(temp_path, pagesize=page_size)

        # Should not raise any exceptions
        draw_cutting_guides(c, layout, config)

        c.save()
        assert Path(temp_path).exists()
    finally:
        Path(temp_path).unlink()


def test_draw_card_border():
    """Test that card border can be drawn without errors."""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(cards_per_page=4, border_color=(0.5, 0.5, 0.5))
        layout = calculate_layout(config)
        geom = CardGeometry(x=10, y=10, width=50, height=70)

        page_size = (mm_to_points(layout.page_width), mm_to_points(layout.page_height))
        c = canvas.Canvas(temp_path, pagesize=page_size)

        # Should not raise any exceptions
        draw_card_border(c, geom, config)

        c.save()
        assert Path(temp_path).exists()
    finally:
        Path(temp_path).unlink()
