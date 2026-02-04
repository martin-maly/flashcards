# Claude Context: Flashcards PDF Generator

This document provides context for Claude (AI assistant) when working with this codebase. It contains essential information to quickly understand the project structure, conventions, and key implementation details.

## Project Overview

**Purpose**: Generate two-sided PDF flashcards for studying from CSV/JSON/YAML input files.

**Tech Stack**: Python 3.8+, ReportLab (PDF), Click (CLI), Pillow (images), PyYAML

**Current Version**: 1.1.0 (All phases 1-5 complete)

## Quick Navigation

- **Entry point**: `src/main.py` (CLI) or `python -m src`
- **Core logic**: `src/generator.py` (PDF generation)
- **Parsers**: `src/parser.py` (CSV/JSON/YAML)
- **Layout**: `src/layout.py` (card positioning)
- **Config**: `src/config.py` (dataclasses)
- **Templates**: `src/templates.py` (8 pre-configured styles)
- **Tests**: `tests/` (80+ tests, >95% coverage)

## Architecture Overview

### Data Flow
```
Input File (CSV/JSON/YAML)
    ↓ [parser.py]
List[Flashcard]
    ↓ [config.py]
PrintConfig
    ↓ [layout.py]
PageLayout + CardGeometry
    ↓ [generator.py]
PDF File (two-sided, aligned)
```

### Key Design Patterns

1. **Dataclasses for Configuration**: `PrintConfig` and `Flashcard` use dataclasses with validation in `__post_init__`. `Flashcard` includes optional `number` field (Phase 5) for question numbering.

2. **Strategy Pattern for Parsing**: Different parsers (CSV/JSON/YAML) implement same interface, auto-detected by file extension

3. **Template Pattern**: Pre-configured color schemes in `templates.py` applied to `PrintConfig`

4. **Coordinate System**: ReportLab uses points from bottom-left; we convert mm → points consistently

5. **Duplex Alignment**: Back pages mirror column positions for flip-on-long-edge printing

## Critical Implementation Details

### Font Scaling Algorithm (Phase 3)
Location: `src/generator.py::calculate_optimal_font_size()`

The auto-scaling reduces font size iteratively until text fits:
```python
while current_size >= min_font_size:
    lines = wrap_text_to_lines(text, width, font_family, current_size, canvas)
    if len(lines) * line_height <= available_height:
        return current_size
    current_size -= 1
```

**Important**: Always call `wrap_text_to_lines()` before calculating height to get accurate line count.

### Card Back-Side Mirroring
Location: `src/generator.py::generate_pdf()` (lines ~316-321)

For duplex printing (flip on long edge):
```python
# Mirror column position for back side
row = i // layout.cols
col = i % layout.cols
mirrored_col = layout.cols - 1 - col  # KEY: Reverse column order
mirrored_idx = row * layout.cols + mirrored_col
```

**Why**: When you flip paper along long edge, rightmost card becomes leftmost.

### Color Validation
Location: `src/config.py::PrintConfig.__post_init__()`

All colors must be RGB tuples with values 0-1:
```python
if len(color) != 3 or not all(0 <= c <= 1 for c in color):
    raise ValueError(f"{color_name} must be RGB tuple with values 0-1")
```

**Note**: ReportLab uses 0-1 range, not 0-255.

### Image Positioning
Location: `src/generator.py::draw_card_text()`

Images reserve 40% of card height, positioned at top:
```python
if image_path:
    image_height = available_height * 0.4
    available_height -= image_height + padding  # Text gets remaining space
```

### Question Number Display (Phase 5)
Location: `src/generator.py::draw_card_text()`

Numbers are drawn in the top right corner of answer cards:
```python
if card_number:
    number_font_size = max(8, config.font_size * 0.6)  # Smaller font
    c.setFillColorRGB(0.5, 0.5, 0.5)  # Gray color
    number_x = card_x + card_width - padding - number_width
    number_y = card_y + card_height - padding - number_font_size
    c.drawString(number_x, number_y, card_number)
```

**Important**: The number is only passed to `draw_card_text()` for answer cards, not question cards.

## Common Modification Patterns

### Adding a New Template
File: `src/templates.py`

```python
TEMPLATES["template-name"] = {
    "description": "Brief description",
    "background_color": (0.9, 0.9, 0.9),  # RGB 0-1
    "text_color": (0, 0, 0),
    "border_color": (0.5, 0.5, 0.5),
    "show_borders": True/False,
}
```

### Adding a New Layout
File: `src/layout.py`

Add to `GRID_LAYOUTS`:
```python
GRID_LAYOUTS = {
    # cards_per_page: (rows, cols)
    12: (3, 4),  # New 3x4 layout
}
```

Update validation in `src/config.py`:
```python
if self.cards_per_page not in [2, 4, 6, 8, 9, 12]:  # Add 12
```

### Adding a New Paper Size
File: `src/layout.py`

```python
PAPER_SIZES = {
    "a4": (210, 297),      # mm
    "letter": (215.9, 279.4),
    "legal": (215.9, 355.6),  # New size
}
```

Update literal type in `src/config.py`:
```python
paper_size: Literal["a4", "letter", "legal"] = "letter"
```

### Adding Image Metadata to CSV
**Current limitation**: CSV format doesn't support image paths (only JSON/YAML).

To add CSV image support:
1. Add optional columns `question_image` and `answer_image` to CSV parser
2. Update `src/parser.py::parse_csv()` to extract these columns
3. Create Flashcard with image paths

## Testing Conventions

### Test File Organization
- `test_parser.py` - CSV parsing
- `test_json_parser.py` - JSON parsing
- `test_yaml_parser.py` - YAML parsing
- `test_generator.py` - PDF generation
- `test_layout.py` - Layout calculations
- `test_phase3.py` - Phase 3 features (images, colors, templates)
- `test_phase5.py` - Phase 5 features (question numbers)
- `test_integration.py` - End-to-end workflows

### Test Naming Convention
```python
def test_<component>_<condition>_<expected>():
    """Test that component does expected when condition."""
```

Examples:
- `test_parse_csv_valid()` - CSV parser with valid input
- `test_generate_pdf_with_borders()` - PDF generation with borders enabled
- `test_apply_template_invalid()` - Template application with invalid name

### Temporary Files in Tests
Always use `tempfile` and clean up:
```python
with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
    temp_path = f.name
try:
    # Test code
finally:
    Path(temp_path).unlink()
```

## Common Pitfalls & Solutions

### 1. Coordinate System Confusion
**Problem**: ReportLab origin is bottom-left, not top-left.

**Solution**: Use `layout.get_card_geometry()` which calculates from bottom:
```python
y = page_height - margin - (row + 1) * card_height  # From bottom
```

### 2. Font Scaling Doesn't Converge
**Problem**: `calculate_optimal_font_size()` returns min_font_size but text still doesn't fit.

**Solution**: This is expected behavior. At minimum font size, we stop reducing and display anyway (better than crashing).

### 3. Image Not Showing
**Problem**: Image path in JSON but not rendering.

**Solution**: Check:
- Path is relative to execution directory (not JSON file location)
- File exists: `Path(image_path).exists()`
- Exception is caught silently in `draw_card_text()` (by design)

### 4. Colors Look Wrong
**Problem**: Colors specified as 0-255 instead of 0-1.

**Solution**: Convert RGB values:
```python
# Wrong
text_color = (255, 0, 0)  # Error: values must be 0-1

# Correct
text_color = (1.0, 0, 0)  # Red
```

### 5. Back Side Misaligned
**Problem**: Card backs don't align with fronts after printing.

**Solution**: Ensure:
- Column mirroring is applied (see "Card Back-Side Mirroring" above)
- Printer set to "Flip on long edge"
- Printer scaling set to "None" or "100%"

## Dependencies Deep Dive

### ReportLab (PDF Generation)
- **canvas.Canvas**: Main drawing surface
- **stringWidth()**: Calculate text width for wrapping
- **setFont()**: Must call before stringWidth()
- **Units**: Use `mm` from `reportlab.lib.units` or `mm_to_points()`

### Pillow (Image Processing)
- Only used to open images: `PILImage.open(path)`
- Get dimensions: `img.size` returns `(width, height)`
- ReportLab handles rendering via `ImageReader`

### Click (CLI)
- `@click.command()` on main function
- `@click.option()` for flags and parameters
- `@click.argument()` for positional args
- `click.echo()` for output (not print)

### PyYAML (YAML Parsing)
- Use `yaml.safe_load()` (not `yaml.load()` - security)
- Returns dict or list depending on YAML structure

## File Encoding & Internationalization

All files use UTF-8 encoding:
```python
with open(path, "r", encoding="utf-8") as f:
```

Supported characters: Full Unicode support via UTF-8.

**Limitation**: Font must support characters (Helvetica supports Latin, limited beyond that).

## Performance Considerations

### Current Performance
- **Small files** (<100 cards): <1 second
- **Medium files** (100-1000 cards): 1-5 seconds
- **Large files** (>1000 cards): Linear scaling

### Optimization Opportunities
1. **Image caching**: Reuse ImageReader for repeated images
2. **Font metrics caching**: Cache stringWidth() calculations
3. **Parallel page generation**: Generate pages concurrently (complex due to ReportLab)

### Memory Usage
- **Images**: Loaded into memory during generation
- **Large datasets**: Consider streaming for 10,000+ cards

## Error Handling Philosophy

1. **Validation**: Fail fast in `__post_init__()` with clear messages
2. **Parsing**: Raise `ValueError` with specific error details (row number, field name)
3. **Generation**: Continue when possible (e.g., missing images), don't crash
4. **CLI**: Catch exceptions and display user-friendly messages via `click.echo()`

## Future Enhancement Ideas

See CHANGELOG.md "Unreleased / Future Considerations" section.

**High-value additions**:
1. **Config files**: YAML config to avoid long CLI flags
2. **Batch processing**: Generate multiple PDFs from directory
3. **Preview mode**: Generate 1-page PDF for testing
4. **Web interface**: Flask/FastAPI frontend
5. **Image preprocessing**: Auto-crop, enhance contrast

## Getting Help for Future Claude Sessions

When resuming work:

1. **Read this file first** to understand architecture
2. **Check SPECIFICATION.md** for original requirements
3. **Review tests** for usage examples
4. **Check git history** for implementation rationale
5. **Run test suite** to verify understanding

## Key Contacts & Resources

- **Author**: Martin Maly (martin@zapisnik.net)
- **License**: MIT (see LICENSE file)
- **Documentation**: See README.md, EXAMPLES.md, QUICKSTART.md
- **Contributing**: See CONTRIBUTING.md
- **Issue Tracker**: (Add when available)

---

**Last Updated**: 2026-02-03 (Phase 5 completion)
**Claude Sessions**: Original implementation completed in single session with phases 1-4, Phase 5 added subsequently
