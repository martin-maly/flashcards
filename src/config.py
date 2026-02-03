"""Configuration classes for flashcard generation."""

from dataclasses import dataclass
from typing import Literal


@dataclass
class PrintConfig:
    """Configuration for PDF generation."""

    paper_size: Literal["a4", "letter"] = "letter"
    cards_per_page: int = 4
    orientation: Literal["portrait", "landscape"] = "portrait"
    font_family: str = "Helvetica"
    font_size: int = 12
    show_borders: bool = False
    show_guides: bool = False
    margin: float = 10.0  # mm
    card_padding: float = 5.0  # mm

    def __post_init__(self):
        """Validate configuration values."""
        if self.cards_per_page not in [2, 4, 6, 8, 9]:
            raise ValueError(f"cards_per_page must be 2, 4, 6, 8, or 9, got {self.cards_per_page}")
        if self.paper_size not in ["a4", "letter"]:
            raise ValueError(f"paper_size must be 'a4' or 'letter', got {self.paper_size}")
        if self.orientation not in ["portrait", "landscape"]:
            raise ValueError(f"orientation must be 'portrait' or 'landscape', got {self.orientation}")


@dataclass
class Flashcard:
    """A single flashcard with question and answer."""

    question: str
    answer: str
    metadata: dict = None

    def __post_init__(self):
        """Initialize metadata if not provided."""
        if self.metadata is None:
            self.metadata = {}
