"""Tests for Phase 3 features: font scaling, images, colors, templates."""

import tempfile
from pathlib import Path

import pytest
from PIL import Image as PILImage

from src.config import Flashcard, PrintConfig
from src.generator import (
    generate_pdf,
    calculate_optimal_font_size,
    wrap_text_to_lines,
    mm_to_points,
)
from src.layout import calculate_layout
from src.templates import (
    get_available_templates,
    apply_template,
    create_config_from_template,
)
from reportlab.pdfgen import canvas


def test_config_with_colors():
    """Test PrintConfig with custom colors."""
    config = PrintConfig(
        text_color=(0.2, 0.2, 0.2),
        background_color=(0.9, 0.9, 0.9),
        border_color=(0.5, 0.5, 0.5),
    )
    assert config.text_color == (0.2, 0.2, 0.2)
    assert config.background_color == (0.9, 0.9, 0.9)
    assert config.border_color == (0.5, 0.5, 0.5)


def test_config_invalid_colors():
    """Test that invalid colors raise errors."""
    with pytest.raises(ValueError, match="RGB tuple"):
        PrintConfig(text_color=(1.5, 0, 0))

    with pytest.raises(ValueError, match="RGB tuple"):
        PrintConfig(text_color=(0, 0))


def test_config_auto_scale_options():
    """Test auto-scaling configuration options."""
    config = PrintConfig(auto_scale_font=True, min_font_size=6)
    assert config.auto_scale_font is True
    assert config.min_font_size == 6


def test_config_invalid_min_font_size():
    """Test that invalid min_font_size raises error."""
    with pytest.raises(ValueError, match="min_font_size"):
        PrintConfig(min_font_size=20, font_size=12)


def test_flashcard_with_images():
    """Test Flashcard with image paths."""
    card = Flashcard(
        question="Q",
        answer="A",
        question_image="path/to/q.png",
        answer_image="path/to/a.png",
    )
    assert card.question_image == "path/to/q.png"
    assert card.answer_image == "path/to/a.png"


def test_wrap_text_to_lines():
    """Test text wrapping function."""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig()
        layout = calculate_layout(config)
        page_size = (mm_to_points(layout.page_width), mm_to_points(layout.page_height))
        c = canvas.Canvas(temp_path, pagesize=page_size)

        text = "This is a very long text that should be wrapped into multiple lines"
        lines = wrap_text_to_lines(text, 100, "Helvetica", 12, c)

        assert len(lines) > 1
        assert all(isinstance(line, str) for line in lines)
    finally:
        Path(temp_path).unlink()


def test_calculate_optimal_font_size():
    """Test automatic font size calculation."""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig()
        layout = calculate_layout(config)
        page_size = (mm_to_points(layout.page_width), mm_to_points(layout.page_height))
        c = canvas.Canvas(temp_path, pagesize=page_size)

        short_text = "Short"
        size = calculate_optimal_font_size(short_text, 200, 100, 12, 6, "Helvetica", c)
        assert size == 12  # Should fit at full size

        long_text = "This is an extremely long text " * 20
        size = calculate_optimal_font_size(long_text, 200, 100, 12, 6, "Helvetica", c)
        assert size < 12  # Should be scaled down
        assert size >= 6  # Should not go below minimum
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_background_color():
    """Test PDF generation with background color."""
    flashcards = [Flashcard("Q", "A")]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(background_color=(0.9, 0.9, 0.9))
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_auto_scaling_disabled():
    """Test PDF generation with auto-scaling disabled."""
    flashcards = [Flashcard("Q" * 100, "A" * 100)]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig(auto_scale_font=False)
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_image():
    """Test PDF generation with image (missing image, should not crash)."""
    flashcards = [Flashcard("Q", "A", question_image="nonexistent.png")]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig()
        generate_pdf(flashcards, temp_path, config)

        # Should complete without error even if image doesn't exist
        assert Path(temp_path).exists()
    finally:
        Path(temp_path).unlink()


def test_generate_pdf_with_real_image():
    """Test PDF generation with actual image file."""
    # Create a simple test image
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as img_file:
        img = PILImage.new("RGB", (100, 100), color="red")
        img.save(img_file.name)
        img_path = img_file.name

    flashcards = [Flashcard("Question with image", "Answer", question_image=img_path)]

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        temp_path = f.name

    try:
        config = PrintConfig()
        generate_pdf(flashcards, temp_path, config)

        assert Path(temp_path).exists()
        assert Path(temp_path).stat().st_size > 0
    finally:
        Path(temp_path).unlink()
        Path(img_path).unlink()


def test_get_available_templates():
    """Test getting available templates."""
    templates = get_available_templates()

    assert isinstance(templates, dict)
    assert "default" in templates
    assert "classic" in templates
    assert "modern" in templates
    assert all(isinstance(desc, str) for desc in templates.values())


def test_apply_template():
    """Test applying a template to config."""
    config = PrintConfig()
    config = apply_template(config, "classic")

    assert config.background_color is not None
    assert config.show_borders is True


def test_apply_invalid_template():
    """Test that invalid template name raises error."""
    config = PrintConfig()

    with pytest.raises(ValueError, match="Unknown template"):
        apply_template(config, "nonexistent")


def test_create_config_from_template():
    """Test creating config from template."""
    config = create_config_from_template("modern", cards_per_page=6)

    assert config.cards_per_page == 6
    assert config.background_color is not None


def test_template_high_contrast():
    """Test high-contrast template."""
    config = create_config_from_template("high-contrast")

    assert config.background_color == (1, 1, 1)
    assert config.text_color == (0, 0, 0)
    assert config.show_borders is True


def test_template_dark():
    """Test dark mode template."""
    config = create_config_from_template("dark")

    # Dark background, light text
    assert config.background_color[0] < 0.5
    assert config.text_color[0] > 0.5
