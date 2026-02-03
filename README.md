# Flashcards PDF Generator

A Python application that generates two-sided PDF files containing flashcards for studying. Perfect for creating physical flashcards that can be printed and cut out.

## Features

- Generate two-sided PDFs with questions on one side and answers on the other
- Multiple layout options (2, 4, 6, 8, or 9 cards per page)
- Support for A4 and Letter paper sizes
- Portrait and landscape orientations
- Customizable fonts and font sizes
- Optional card borders
- Proper alignment for duplex printing
- UTF-8 support for international characters

## Installation

1. Clone this repository or download the source code
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Generate flashcards from a CSV file:

```bash
python -m src.main examples/sample_flashcards.csv -o output.pdf
```

### Command Line Options

```
Usage: python -m src.main [OPTIONS] INPUT_FILE

Options:
  -o, --output PATH              Output PDF file path (default: flashcards.pdf)
  -n, --cards-per-page [2|4|6|8|9]
                                 Number of cards per page (default: 4)
  -p, --paper [a4|letter]        Paper size (default: a4)
  -f, --font-size INTEGER        Font size in points (default: 12)
  -b, --with-borders             Include card borders
  --orientation [portrait|landscape]
                                 Page orientation (default: portrait)
  --font TEXT                    Font family (default: Helvetica)
  --help                         Show this message and exit
```

### Examples

Generate 6 cards per page with borders:
```bash
python -m src.main input.csv -o output.pdf -n 6 -b
```

Use Letter size paper in landscape orientation:
```bash
python -m src.main input.csv -o output.pdf -p letter --orientation landscape
```

Use larger font size:
```bash
python -m src.main input.csv -o output.pdf -f 16
```

## Input Format

The input file should be a CSV file with the following format:

```csv
question,answer
What is the capital of France?,Paris
What is 2 + 2?,4
Who wrote Romeo and Juliet?,William Shakespeare
```

**Requirements:**
- First row must contain headers: `question` and `answer`
- Both question and answer fields are required for each row
- UTF-8 encoding is supported

See `examples/sample_flashcards.csv` for a complete example.

## Printing Instructions

For best results when printing:

1. **Print Settings:**
   - Enable duplex (two-sided) printing
   - Choose "Flip on long edge" option
   - Ensure "Actual size" or "100%" scaling is selected (no fit-to-page)

2. **Process:**
   - Print all pages with duplex setting
   - The PDF is generated with proper back-side alignment
   - Cut along card boundaries (borders can help guide cutting)

3. **Cutting:**
   - Use a paper cutter or scissors
   - If borders are enabled, cut along the border lines
   - Each card will have the question on one side and answer on the other

## Running Tests

Run the test suite with pytest:

```bash
pytest tests/
```

Run with coverage:

```bash
pytest --cov=src tests/
```

## Project Structure

```
flashcards/
├── src/
│   ├── __init__.py
│   ├── main.py          # CLI entry point
│   ├── parser.py        # CSV file parser
│   ├── generator.py     # PDF generation logic
│   ├── layout.py        # Layout calculations
│   └── config.py        # Configuration classes
├── tests/
│   ├── test_parser.py
│   ├── test_generator.py
│   └── test_layout.py
├── examples/
│   └── sample_flashcards.csv
├── requirements.txt
├── README.md
└── SPECIFICATION.md
```

## Dependencies

- **reportlab** - PDF generation
- **click** - Command-line interface
- **pytest** - Testing framework
- **black** - Code formatting
- **pylint** - Code linting

## Development

### Code Formatting

Format code with black:
```bash
black src/ tests/
```

### Linting

Lint code with pylint:
```bash
pylint src/
```

## License

This project is open source and available under the MIT License.

## Future Enhancements

See `SPECIFICATION.md` for planned Phase 2 and Phase 3 features, including:
- JSON and YAML input support
- Image support on flashcards
- Color customization
- Template system for different card styles
- Web interface

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
