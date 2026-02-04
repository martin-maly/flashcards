"""Configuration classes for flashcard generation."""

from dataclasses import dataclass
from typing import Literal, Optional, Tuple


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
    auto_scale_font: bool = True  # Phase 3: Automatic font scaling
    min_font_size: int = 6  # Phase 3: Minimum font size when scaling
    background_color: Optional[Tuple[float, float, float]] = None  # Phase 3: RGB tuple (0-1)
    text_color: Tuple[float, float, float] = (0, 0, 0)  # Phase 3: RGB tuple (0-1)
    border_color: Tuple[float, float, float] = (0.7, 0.7, 0.7)  # Phase 3: RGB tuple (0-1)
    template: Optional[str] = None  # Phase 3: Template name

    def __post_init__(self):
        """Validate configuration values."""
        if self.cards_per_page not in [2, 4, 6, 8, 9]:
            raise ValueError(f"cards_per_page must be 2, 4, 6, 8, or 9, got {self.cards_per_page}")
        if self.paper_size not in ["a4", "letter"]:
            raise ValueError(f"paper_size must be 'a4' or 'letter', got {self.paper_size}")
        if self.orientation not in ["portrait", "landscape"]:
            raise ValueError(f"orientation must be 'portrait' or 'landscape', got {self.orientation}")
        if self.min_font_size < 4 or self.min_font_size > self.font_size:
            raise ValueError(f"min_font_size must be between 4 and font_size ({self.font_size})")

        # Validate colors are in 0-1 range
        for color_name, color in [("background_color", self.background_color),
                                    ("text_color", self.text_color),
                                    ("border_color", self.border_color)]:
            if color is not None:
                if len(color) != 3 or not all(0 <= c <= 1 for c in color):
                    raise ValueError(f"{color_name} must be RGB tuple with values 0-1")


@dataclass
class Flashcard:
    """A single flashcard with question and answer."""

    question: str
    answer: str
    metadata: dict = None
    question_image: Optional[str] = None  # Phase 3: Path to image for question side
    answer_image: Optional[str] = None  # Phase 3: Path to image for answer side
    number: Optional[str] = None  # Phase 5: Optional question number

    def __post_init__(self):
        """Initialize metadata if not provided."""
        if self.metadata is None:
            self.metadata = {}
        # Convert number to string if provided as int
        if self.number is not None:
            self.number = str(self.number)
