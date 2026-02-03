"""Layout calculations for flashcard positioning on pages."""

from dataclasses import dataclass
from typing import Tuple

from src.config import PrintConfig


# Paper sizes in mm
PAPER_SIZES = {
    "a4": (210, 297),
    "letter": (215.9, 279.4),
}

# Grid layouts (rows, cols) for different cards_per_page
GRID_LAYOUTS = {
    2: (1, 2),
    4: (2, 2),
    6: (2, 3),
    8: (2, 4),
    9: (3, 3),
}


@dataclass
class CardGeometry:
    """Geometry information for a single card."""

    x: float  # mm from left
    y: float  # mm from bottom
    width: float  # mm
    height: float  # mm


@dataclass
class PageLayout:
    """Layout information for a page of cards."""

    page_width: float  # mm
    page_height: float  # mm
    rows: int
    cols: int
    card_width: float  # mm
    card_height: float  # mm
    margin: float  # mm
    card_padding: float  # mm

    def get_card_geometry(self, row: int, col: int) -> CardGeometry:
        """
        Get geometry for a card at the given grid position.

        Args:
            row: Row index (0-based, from top)
            col: Column index (0-based, from left)

        Returns:
            CardGeometry object with position and size
        """
        # Calculate position from bottom-left corner
        x = self.margin + col * self.card_width
        y = self.page_height - self.margin - (row + 1) * self.card_height

        return CardGeometry(
            x=x,
            y=y,
            width=self.card_width,
            height=self.card_height,
        )

    def get_all_card_geometries(self) -> list[CardGeometry]:
        """
        Get geometries for all cards on the page.

        Returns:
            List of CardGeometry objects in reading order (left to right, top to bottom)
        """
        geometries = []
        for row in range(self.rows):
            for col in range(self.cols):
                geometries.append(self.get_card_geometry(row, col))
        return geometries


def calculate_layout(config: PrintConfig) -> PageLayout:
    """
    Calculate page layout based on configuration.

    Args:
        config: PrintConfig object with page settings

    Returns:
        PageLayout object with calculated dimensions

    Raises:
        ValueError: If the configuration is invalid
    """
    # Get paper size
    paper_size = PAPER_SIZES.get(config.paper_size)
    if paper_size is None:
        raise ValueError(f"Unknown paper size: {config.paper_size}")

    page_width, page_height = paper_size

    # Swap dimensions for landscape
    if config.orientation == "landscape":
        page_width, page_height = page_height, page_width

    # Get grid layout
    grid = GRID_LAYOUTS.get(config.cards_per_page)
    if grid is None:
        raise ValueError(f"Unsupported cards_per_page: {config.cards_per_page}")

    rows, cols = grid

    # Calculate available space
    available_width = page_width - 2 * config.margin
    available_height = page_height - 2 * config.margin

    # Calculate card dimensions
    card_width = available_width / cols
    card_height = available_height / rows

    return PageLayout(
        page_width=page_width,
        page_height=page_height,
        rows=rows,
        cols=cols,
        card_width=card_width,
        card_height=card_height,
        margin=config.margin,
        card_padding=config.card_padding,
    )
