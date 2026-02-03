"""PDF generation for flashcards."""

from pathlib import Path
from typing import List

from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

from src.config import Flashcard, PrintConfig
from src.layout import calculate_layout, CardGeometry


def mm_to_points(millimeters: float) -> float:
    """Convert millimeters to points (1mm = 2.83465 points)."""
    return millimeters * mm


def draw_card_border(c: canvas.Canvas, geom: CardGeometry):
    """
    Draw a border around a card.

    Args:
        c: ReportLab canvas
        geom: Card geometry
    """
    x = mm_to_points(geom.x)
    y = mm_to_points(geom.y)
    width = mm_to_points(geom.width)
    height = mm_to_points(geom.height)

    c.setStrokeColorRGB(0.7, 0.7, 0.7)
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


def draw_card_text(
    c: canvas.Canvas,
    text: str,
    geom: CardGeometry,
    config: PrintConfig,
):
    """
    Draw text centered in a card.

    Args:
        c: ReportLab canvas
        text: Text to draw
        geom: Card geometry
        config: Print configuration
    """
    # Calculate text area (with padding)
    padding = mm_to_points(config.card_padding)
    text_x = mm_to_points(geom.x) + padding
    text_y = mm_to_points(geom.y) + padding
    text_width = mm_to_points(geom.width) - 2 * padding
    text_height = mm_to_points(geom.height) - 2 * padding

    # Set font
    c.setFont(config.font_family, config.font_size)

    # Calculate center position
    text_obj = c.beginText()
    text_obj.setTextOrigin(0, 0)

    # Simple word wrapping
    words = text.split()
    lines = []
    current_line = []

    for word in words:
        test_line = " ".join(current_line + [word])
        if c.stringWidth(test_line, config.font_family, config.font_size) <= text_width:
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

    # Calculate vertical centering
    line_height = config.font_size * 1.2
    total_height = len(lines) * line_height
    start_y = text_y + (text_height + total_height) / 2 - line_height

    # Draw each line centered
    c.setFillColorRGB(0, 0, 0)
    for i, line in enumerate(lines):
        line_width = c.stringWidth(line, config.font_family, config.font_size)
        x = text_x + (text_width - line_width) / 2
        y = start_y - i * line_height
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
                draw_card_border(c, geom)

            draw_card_text(c, card.question, geom, config)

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
                draw_card_border(c, geom)

            draw_card_text(c, card.answer, geom, config)

        c.showPage()

    # Save the PDF
    c.save()
