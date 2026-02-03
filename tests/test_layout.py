"""Tests for the layout module."""

import pytest

from src.config import PrintConfig
from src.layout import calculate_layout, PAPER_SIZES, GRID_LAYOUTS


def test_calculate_layout_a4_portrait_4_cards():
    """Test layout calculation for A4 portrait with 4 cards."""
    config = PrintConfig(
        paper_size="a4",
        orientation="portrait",
        cards_per_page=4,
        margin=10.0,
    )

    layout = calculate_layout(config)

    assert layout.page_width == PAPER_SIZES["a4"][0]
    assert layout.page_height == PAPER_SIZES["a4"][1]
    assert layout.rows == 2
    assert layout.cols == 2
    assert layout.margin == 10.0

    # Check card dimensions
    expected_width = (layout.page_width - 2 * 10) / 2
    expected_height = (layout.page_height - 2 * 10) / 2
    assert layout.card_width == expected_width
    assert layout.card_height == expected_height


def test_calculate_layout_landscape():
    """Test layout calculation with landscape orientation."""
    config = PrintConfig(
        paper_size="a4",
        orientation="landscape",
        cards_per_page=4,
    )

    layout = calculate_layout(config)

    # Dimensions should be swapped
    assert layout.page_width == PAPER_SIZES["a4"][1]
    assert layout.page_height == PAPER_SIZES["a4"][0]


def test_calculate_layout_letter_size():
    """Test layout calculation with letter size paper."""
    config = PrintConfig(
        paper_size="letter",
        orientation="portrait",
        cards_per_page=4,
    )

    layout = calculate_layout(config)

    assert layout.page_width == PAPER_SIZES["letter"][0]
    assert layout.page_height == PAPER_SIZES["letter"][1]


def test_calculate_layout_different_grid_sizes():
    """Test layout calculation with different grid sizes."""
    for cards_per_page, (expected_rows, expected_cols) in GRID_LAYOUTS.items():
        config = PrintConfig(cards_per_page=cards_per_page)
        layout = calculate_layout(config)

        assert layout.rows == expected_rows
        assert layout.cols == expected_cols
        assert layout.card_width == (layout.page_width - 2 * layout.margin) / expected_cols
        assert layout.card_height == (layout.page_height - 2 * layout.margin) / expected_rows


def test_get_card_geometry():
    """Test getting geometry for specific card positions."""
    config = PrintConfig(
        paper_size="a4",
        cards_per_page=4,
        margin=10.0,
    )
    layout = calculate_layout(config)

    # Test top-left card (row=0, col=0)
    geom = layout.get_card_geometry(0, 0)
    assert geom.x == layout.margin
    assert geom.y == layout.page_height - layout.margin - layout.card_height
    assert geom.width == layout.card_width
    assert geom.height == layout.card_height

    # Test top-right card (row=0, col=1)
    geom = layout.get_card_geometry(0, 1)
    assert geom.x == layout.margin + layout.card_width
    assert geom.y == layout.page_height - layout.margin - layout.card_height

    # Test bottom-left card (row=1, col=0)
    geom = layout.get_card_geometry(1, 0)
    assert geom.x == layout.margin
    assert geom.y == layout.page_height - layout.margin - 2 * layout.card_height


def test_get_all_card_geometries():
    """Test getting geometries for all cards."""
    config = PrintConfig(cards_per_page=6)
    layout = calculate_layout(config)

    geometries = layout.get_all_card_geometries()

    assert len(geometries) == 6

    # Check that all geometries are valid
    for geom in geometries:
        assert geom.width == layout.card_width
        assert geom.height == layout.card_height
        assert geom.x >= layout.margin
        assert geom.y >= layout.margin


def test_invalid_config():
    """Test that invalid configurations raise errors."""
    # Invalid cards_per_page
    with pytest.raises(ValueError, match="cards_per_page"):
        PrintConfig(cards_per_page=5)

    # Invalid paper_size
    with pytest.raises(ValueError, match="paper_size"):
        PrintConfig(paper_size="legal")

    # Invalid orientation
    with pytest.raises(ValueError, match="orientation"):
        PrintConfig(orientation="vertical")
