# Flashcards Application Specification

## Overview
A Python application that generates two-sided PDF files containing flashcards for studying. The application will allow users to create flashcards with questions on one side and answers on the other, properly formatted for double-sided printing.

## Core Requirements

### 1. Functionality
- Generate PDF files with flashcards that can be printed double-sided
- Support multiple flashcards per sheet (e.g., 2x2, 3x3 grid)
- Ensure proper alignment between front (questions) and back (answers) sides
- Allow customization of card size and layout
- Support text formatting (font size, style, alignment)
- Handle multiple flashcard sets in a single PDF

### 2. Input Format
- Accept flashcard data from structured file formats:
  - CSV (question, answer columns)
  - JSON (array of flashcard objects)
  - YAML (list of flashcard entries)
- Support UTF-8 encoding for international characters

### 3. Output Format
- Generate PDF files optimized for printing
- Support standard paper sizes (A4, Letter)
- Ensure correct page ordering for duplex printing
- Include cut lines/guides (optional)
- Support margins and padding customization

### 4. Layout Options
- Cards per page: 2, 4, 6, 8, 9 cards
- Orientation: portrait or landscape
- Card borders: optional, customizable thickness
- Text alignment: center, left, right
- Font selection: common system fonts
- Font size: adjustable per card or globally

### 5. PDF Library
Use **ReportLab** as the primary PDF generation library:
- Open source (BSD license)
- Mature and well-maintained
- Excellent documentation
- Powerful layout and drawing capabilities
- Supports custom fonts, colors, and graphics
- Cross-platform compatibility

Alternative: **PyPDF2** or **FPDF** for simpler implementations if needed

## Technical Architecture

### Project Structure
```
flashcards/
├── src/
│   ├── __init__.py
│   ├── main.py              # CLI entry point
│   ├── parser.py            # Input file parsers (CSV, JSON, YAML)
│   ├── generator.py         # PDF generation logic
│   ├── layout.py            # Layout calculations and positioning
│   └── config.py            # Configuration management
├── tests/
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_generator.py
│   └── test_layout.py
├── examples/
│   ├── sample_flashcards.csv
│   ├── sample_flashcards.json
│   └── sample_flashcards.yaml
├── requirements.txt
├── setup.py
├── README.md
└── SPECIFICATION.md
```

### Dependencies
- **reportlab**: PDF generation
- **PyYAML**: YAML file parsing
- **click** or **argparse**: CLI interface
- **pytest**: Testing framework
- **black**: Code formatting
- **pylint**: Code linting

## Command Line Interface

### Basic Usage
```bash
# Generate flashcards from CSV
python -m flashcards input.csv -o output.pdf

# Specify layout
python -m flashcards input.json -o output.pdf --cards-per-page 6 --paper a4

# Customize appearance
python -m flashcards input.yaml -o output.pdf --font-size 14 --with-borders
```

### CLI Arguments
- `input`: Path to input file (required)
- `-o, --output`: Output PDF file path (default: flashcards.pdf)
- `-n, --cards-per-page`: Number of cards per page (default: 4)
- `-p, --paper`: Paper size: a4, letter (default: a4)
- `-f, --font-size`: Font size in points (default: 12)
- `-b, --with-borders`: Include card borders (flag)
- `-g, --with-guides`: Include cutting guides (flag)
- `--orientation`: Page orientation: portrait, landscape (default: portrait)
- `--font`: Font family (default: Helvetica)

## Data Model

### Flashcard Object
```python
class Flashcard:
    question: str  # Front side text
    answer: str    # Back side text
    metadata: dict # Optional metadata (tags, category, etc.)
```

### Configuration Object
```python
class PrintConfig:
    paper_size: str          # 'a4' or 'letter'
    cards_per_page: int      # 2, 4, 6, 8, or 9
    orientation: str         # 'portrait' or 'landscape'
    font_family: str         # Font name
    font_size: int           # Font size in points
    show_borders: bool       # Draw card borders
    show_guides: bool        # Show cutting guides
    margin: float            # Page margin in mm
    card_padding: float      # Internal card padding in mm
```

## Implementation Phases

### Phase 1: Core Functionality
- Basic CSV input parsing
- Simple 2x2 grid layout
- PDF generation with ReportLab
- Front and back page generation
- CLI interface

### Phase 2: Enhanced Features
- JSON and YAML input support
- Multiple layout options (6, 8, 9 cards per page)
- Custom fonts and sizes
- Border and guide options

### Phase 3: Advanced Features
- Text overflow handling (automatic font scaling)
- Support for images on flashcards
- Color customization
- Template system for different card styles

### Phase 4: Polish
- Comprehensive testing
- Documentation
- Example files

## Phase 5: Question number
- Accept optional question number in the input file (yaml, json, csv)
- Print the question number in the top right corner of the answer
- Do not print question number if missing in the input file

## Printing Guidelines

### Double-Sided Printing
1. Print all odd pages (fronts)
2. Reinsert paper maintaining correct orientation
3. Print all even pages (backs)
4. The application will handle proper back-side ordering

### Card Extraction
- Cut along guides (if enabled)
- Each card will have question on one side, answer on the other
- Cards should align perfectly when cut

## Success Criteria
- Successfully generates PDFs with aligned front/back sides
- Supports at least CSV and JSON input formats
- Handles common use cases (4-9 cards per page)
- Clean, maintainable code with >80% test coverage
- Clear documentation and examples
- Works on Windows, macOS, and Linux

## Future Enhancements
- Web interface for browser-based generation
- Spaced repetition scheduling hints
- QR codes linking to external resources
- Mobile app for studying generated flashcards
- Database storage for flashcard collections
- Export to other formats (Anki, Quizlet, etc.)
