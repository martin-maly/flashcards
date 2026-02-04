"""PDF generation for flashcards."""

from pathlib import Path
from typing import List, Optional

from PIL import Image as PILImage
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

from src.config import Flashcard, PrintConfig
from src.layout import calculate_layout, CardGeometry


def mm_to_points(millimeters: float) -> float:
    """Convert millimeters to points (1mm = 2.83465 points)."""
    return millimeters * mm


def draw_card_border(c: canvas.Canvas, geom: CardGeometry, config: PrintConfig):
    """
    Draw a border around a card.

    Args:
        c: ReportLab canvas
        geom: Card geometry
        config: Print configuration
    """
    x = mm_to_points(geom.x)
    y = mm_to_points(geom.y)
    width = mm_to_points(geom.width)
    height = mm_to_points(geom.height)

    c.setStrokeColorRGB(*config.border_color)
    c.setLineWidth(0.5)
    c.rect(x, y, width, height, stroke=1, fill=0)


def draw_cutting_guides(c: canvas.Canvas, layout, config: PrintConfig):
    """
    Draw cutting guides (dashed lines) at card boundaries.

    Args:
        c: ReportLab canvas
        layout: PageLayout object
        config: Print configuration
    """
    c.setStrokeColorRGB(0.8, 0.8, 0.8)
    c.setLineWidth(0.3)
    c.setDash(3, 3)

    page_width_pts = mm_to_points(layout.page_width)
    page_height_pts = mm_to_points(layout.page_height)
    margin_pts = mm_to_points(layout.margin)

    # Draw vertical guides
    for col in range(1, layout.cols):
        x = mm_to_points(layout.margin + col * layout.card_width)
        c.line(x, 0, x, page_height_pts)

    # Draw horizontal guides
    for row in range(1, layout.rows):
        y = mm_to_points(layout.page_height - layout.margin - row * layout.card_height)
        c.line(0, y, page_width_pts, y)

    # Reset dash pattern
    c.setDash()


def wrap_text_to_lines(text: str, width: float, font_family: str, font_size: float, canvas_obj: canvas.Canvas) -> List[str]:
    """
    Wrap text into lines that fit within specified width.

    Args:
        text: Text to wrap
        width: Maximum width in points
        font_family: Font family name
        font_size: Font size in points
        canvas_obj: Canvas object for width calculation

    Returns:
        List of wrapped lines
    """
    words = text.split()
    lines = []
    current_line = []

    for word in words:
        test_line = " ".join(current_line + [word])
        if canvas_obj.stringWidth(test_line, font_family, font_size) <= width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
            else:
                # Single word is too long, add it anyway
                lines.append(word)

    if current_line:
        lines.append(" ".join(current_line))

    return lines


def calculate_optimal_font_size(
    text: str,
    text_width: float,
    text_height: float,
    initial_font_size: int,
    min_font_size: int,
    font_family: str,
    canvas_obj: canvas.Canvas,
) -> int:
    """
    Calculate optimal font size to fit text in available space.

    Args:
        text: Text to fit
        text_width: Available width in points
        text_height: Available height in points
        initial_font_size: Starting font size
        min_font_size: Minimum allowed font size
        font_family: Font family name
        canvas_obj: Canvas object for width calculation

    Returns:
        Optimal font size
    """
    current_size = initial_font_size

    while current_size >= min_font_size:
        lines = wrap_text_to_lines(text, text_width, font_family, current_size, canvas_obj)
        line_height = current_size * 1.2
        total_height = len(lines) * line_height

        if total_height <= text_height:
            return current_size

        current_size -= 1

    return min_font_size


def draw_card_text(
    c: canvas.Canvas,
    text: str,
    geom: CardGeometry,
    config: PrintConfig,
    image_path: Optional[str] = None,
    card_number: Optional[str] = None,
):
    """
    Draw text (and optional image) centered in a card with automatic font scaling.

    Args:
        c: ReportLab canvas
        text: Text to draw
        geom: Card geometry
        config: Print configuration
        image_path: Optional path to image file
        card_number: Optional question number to display in top right corner (Phase 5)
    """
    # Calculate text area (with padding)
    padding = mm_to_points(config.card_padding)
    card_x = mm_to_points(geom.x)
    card_y = mm_to_points(geom.y)
    card_width = mm_to_points(geom.width)
    card_height = mm_to_points(geom.height)

    # Draw background color if specified
    if config.background_color:
        c.setFillColorRGB(*config.background_color)
        c.rect(card_x, card_y, card_width, card_height, stroke=0, fill=1)

    # Phase 5: Draw card number in top right corner if provided
    number_height = 0
    if card_number:
        number_font_size = max(8, config.font_size * 0.6)  # Smaller font for number
        c.setFont(config.font_family, number_font_size)
        c.setFillColorRGB(0.5, 0.5, 0.5)  # Gray color for number
        number_width = c.stringWidth(card_number, config.font_family, number_font_size)
        number_x = card_x + card_width - padding - number_width
        number_y = card_y + card_height - padding - number_font_size
        c.drawString(number_x, number_y, card_number)
        number_height = number_font_size + padding * 0.5  # Reserve space for number

    # Calculate available space for text and image
    text_x = card_x + padding
    text_y = card_y + padding
    available_width = card_width - 2 * padding
    available_height = card_height - 2 * padding - number_height

    # Reserve space for image if provided
    image_height = 0
    if image_path and Path(image_path).exists():
        # Reserve 40% of height for image
        image_height = available_height * 0.4
        available_height -= image_height + padding

    # Calculate optimal font size if auto-scaling is enabled
    if config.auto_scale_font:
        font_size = calculate_optimal_font_size(
            text, available_width, available_height,
            config.font_size, config.min_font_size,
            config.font_family, c
        )
    else:
        font_size = config.font_size

    # Wrap text into lines
    lines = wrap_text_to_lines(text, available_width, config.font_family, font_size, c)

    # Draw image if provided
    if image_path and Path(image_path).exists() and image_height > 0:
        try:
            img = PILImage.open(image_path)
            img_width, img_height = img.size
            aspect_ratio = img_width / img_height

            # Calculate image dimensions
            display_height = image_height
            display_width = display_height * aspect_ratio

            # Scale if too wide
            if display_width > available_width:
                display_width = available_width
                display_height = display_width / aspect_ratio

            # Center image horizontally
            img_x = text_x + (available_width - display_width) / 2
            img_y = card_y + card_height - padding - display_height

            c.drawImage(ImageReader(image_path), img_x, img_y,
                       width=display_width, height=display_height,
                       preserveAspectRatio=True)
        except Exception:
            # If image fails to load, continue without it
            pass

    # Calculate vertical position for text
    line_height = font_size * 1.2
    total_text_height = len(lines) * line_height

    if image_height > 0:
        # Position text below image
        start_y = card_y + card_height - padding - image_height - padding - line_height
    else:
        # Center text vertically
        start_y = text_y + (available_height + total_text_height) / 2 - line_height

    # Draw each line centered
    c.setFillColorRGB(*config.text_color)
    for i, line in enumerate(lines):
        line_width = c.stringWidth(line, config.font_family, font_size)
        x = text_x + (available_width - line_width) / 2
        y = start_y - i * line_height
        c.setFont(config.font_family, font_size)
        c.drawString(x, y, line)


def generate_pdf(
    flashcards: List[Flashcard],
    output_path: str,
    config: PrintConfig,
):
    """
    Generate a PDF file with flashcards.

    Creates a two-sided PDF where:
    - Odd pages contain questions (fronts)
    - Even pages contain answers (backs) in reverse order for proper alignment

    Args:
        flashcards: List of flashcard objects
        output_path: Path where the PDF will be saved
        config: Print configuration

    Raises:
        ValueError: If flashcards list is empty
    """
    if not flashcards:
        raise ValueError("Cannot generate PDF: flashcards list is empty")

    # Calculate layout
    layout = calculate_layout(config)
    cards_per_page = config.cards_per_page

    # Create output directory if needed
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    # Create PDF canvas
    page_size = (mm_to_points(layout.page_width), mm_to_points(layout.page_height))
    c = canvas.Canvas(output_path, pagesize=page_size)

    # Calculate number of pages needed
    total_cards = len(flashcards)
    pages_needed = (total_cards + cards_per_page - 1) // cards_per_page

    # Generate pages in pairs (front + back)
    for page_num in range(pages_needed):
        start_idx = page_num * cards_per_page
        end_idx = min(start_idx + cards_per_page, total_cards)
        page_cards = flashcards[start_idx:end_idx]

        # FRONT PAGE (questions)
        geometries = layout.get_all_card_geometries()

        if config.show_guides:
            draw_cutting_guides(c, layout, config)

        for i, card in enumerate(page_cards):
            geom = geometries[i]

            if config.show_borders:
                draw_card_border(c, geom, config)

            draw_card_text(c, card.question, geom, config, card.question_image)

        c.showPage()

        # BACK PAGE (answers) - reversed for proper alignment when printed duplex
        # When you flip the page over (along the long edge), the rightmost card
        # on the front becomes the leftmost card on the back
        back_geometries = layout.get_all_card_geometries()

        if config.show_guides:
            draw_cutting_guides(c, layout, config)

        for i, card in enumerate(page_cards):
            # Mirror the column position for back side
            row = i // layout.cols
            col = i % layout.cols
            mirrored_col = layout.cols - 1 - col
            mirrored_idx = row * layout.cols + mirrored_col

            geom = back_geometries[mirrored_idx]

            if config.show_borders:
                draw_card_border(c, geom, config)

            # Phase 5: Pass card number for answer side
            draw_card_text(c, card.answer, geom, config, card.answer_image, card.number)

        c.showPage()

    # Save the PDF
    c.save()
