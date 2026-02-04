# Flashcards PDF Generator

A Python application that generates two-sided PDF files containing flashcards for studying. Perfect for creating physical flashcards that can be printed and cut out.

## Features

- Generate two-sided PDFs with questions on one side and answers on the other
- **Multiple input formats:** CSV, JSON, and YAML (auto-detected by file extension)
- Multiple layout options (2, 4, 6, 8, or 9 cards per page)
- Support for A4 and Letter paper sizes
- Portrait and landscape orientations
- Customizable fonts and font sizes
- **Automatic font scaling** to fit long text (Phase 3)
- **Image support** on flashcards (Phase 3)
- **Color customization** for text, background, and borders (Phase 3)
- **8 pre-configured templates** for different styles (Phase 3)
- Optional card borders
- **Optional cutting guides** for easier card extraction
- Proper alignment for duplex printing
- UTF-8 support for international characters
- Metadata support in JSON/YAML formats
- **Question numbers** displayed on answer side (Phase 5)

## Installation

1. Clone this repository or download the source code
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Generate flashcards from any supported format (CSV, JSON, or YAML):

```bash
python -m src.main examples/sample_flashcards.csv -o output.pdf
python -m src.main examples/sample_flashcards.json -o output.pdf
python -m src.main examples/sample_flashcards.yaml -o output.pdf
```

The format is auto-detected based on file extension.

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
  -g, --with-guides              Include cutting guides
  --orientation [portrait|landscape]
                                 Page orientation (default: portrait)
  --font TEXT                    Font family (default: Helvetica)
  --template [default|classic|modern|high-contrast|pastel-blue|pastel-green|pastel-yellow|dark]
                                 Use a pre-configured template (Phase 3)
  --no-auto-scale                Disable automatic font scaling (Phase 3)
  --help                         Show this message and exit
```

### Examples

Generate 6 cards per page with borders:
```bash
python -m src.main input.csv -o output.pdf -n 6 -b
```

Generate with cutting guides for easier card extraction:
```bash
python -m src.main input.json -o output.pdf -g
```

Generate with both borders and guides:
```bash
python -m src.main input.yaml -o output.pdf -b -g
```

Use Letter size paper in landscape orientation:
```bash
python -m src.main input.csv -o output.pdf -p letter --orientation landscape
```

Use larger font size:
```bash
python -m src.main input.csv -o output.pdf -f 16
```

Generate 9 cards per page (3x3 grid):
```bash
python -m src.main input.json -o output.pdf -n 9
```

Use a template for styled cards (Phase 3):
```bash
python -m src.main input.csv -o output.pdf --template classic
python -m src.main input.json -o output.pdf --template pastel-blue
python -m src.main input.yaml -o output.pdf --template dark
```

Disable automatic font scaling (Phase 3):
```bash
python -m src.main input.csv -o output.pdf --no-auto-scale
```

## Input Formats

The application supports three input formats: CSV, JSON, and YAML. The format is auto-detected based on the file extension.

### CSV Format

```csv
question,answer
What is the capital of France?,Paris
What is 2 + 2?,4
Who wrote Romeo and Juliet?,William Shakespeare
```

With optional question numbers (Phase 5):
```csv
number,question,answer
1,What is the capital of France?,Paris
2,What is 2 + 2?,4
3,Who wrote Romeo and Juliet?,William Shakespeare
```

**Requirements:**
- First row must contain headers: `question` and `answer` (required), `number` (optional)
- Both question and answer fields are required for each row
- UTF-8 encoding is supported

### JSON Format

Array format:
```json
[
  {"question": "What is the capital of France?", "answer": "Paris"},
  {"question": "What is 2 + 2?", "answer": "4"}
]
```

With optional question numbers (Phase 5):
```json
[
  {"number": 1, "question": "What is the capital of France?", "answer": "Paris"},
  {"number": 2, "question": "What is 2 + 2?", "answer": "4"}
]
```

Or object format with metadata:
```json
{
  "flashcards": [
    {
      "question": "What is Python?",
      "answer": "A programming language",
      "category": "programming",
      "difficulty": "easy"
    }
  ]
}
```

### YAML Format

```yaml
- question: What is the capital of France?
  answer: Paris

- question: What is 2 + 2?
  answer: "4"
```

With optional question numbers (Phase 5):
```yaml
- number: 1
  question: What is the capital of France?
  answer: Paris

- number: 2
  question: What is 2 + 2?
  answer: "4"
```

Or with metadata:
```yaml
flashcards:
  - question: What is Python?
    answer: A programming language
    category: programming
    difficulty: easy
```

### Images (Phase 3)

You can add images to flashcards in JSON and YAML formats:

```json
[
  {
    "question": "What is this flag?",
    "question_image": "path/to/flag.png",
    "answer": "France"
  },
  {
    "question": "Math diagram",
    "question_image": "path/to/diagram.png",
    "answer": "Solution",
    "answer_image": "path/to/solution.png"
  }
]
```

Images are automatically scaled and positioned above the text on each card.

**Note:** Extra fields (beyond `question`, `answer`, `question_image`, `answer_image`, `number`) are stored as metadata.

See the `examples/` directory for complete examples of all formats.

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
   - If cutting guides are enabled (-g flag), follow the dashed lines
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
│   ├── parser.py        # Input file parsers (CSV, JSON, YAML)
│   ├── generator.py     # PDF generation logic
│   ├── layout.py        # Layout calculations
│   └── config.py        # Configuration classes
├── tests/
│   ├── test_parser.py
│   ├── test_json_parser.py
│   ├── test_yaml_parser.py
│   ├── test_generator.py
│   └── test_layout.py
├── examples/
│   ├── sample_flashcards.csv
│   ├── sample_flashcards.json
│   └── sample_flashcards.yaml
├── requirements.txt
├── README.md
└── SPECIFICATION.md
```

## Dependencies

- **reportlab** - PDF generation
- **click** - Command-line interface
- **PyYAML** - YAML file parsing
- **Pillow** - Image processing (Phase 3)
- **pytest** - Testing framework
- **pytest-cov** - Test coverage reporting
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

## Test Coverage

Current test coverage is >95% across all modules:
- **config.py**: 100%
- **parser.py**: 97%
- **generator.py**: 99%
- **layout.py**: 94%

Run tests with coverage report:
```bash
pytest --cov=src --cov-report=term-missing tests/
```

## License

This project is open source and available under the MIT License.

## Implementation Status

### ✅ Phase 1 (Completed)
- Basic CSV input parsing
- Simple 2x2 grid layout (4 cards per page)
- PDF generation with ReportLab
- Front and back page generation
- CLI interface

### ✅ Phase 2 (Completed)
- JSON and YAML input support
- Multiple layout options (2, 4, 6, 8, 9 cards per page)
- Custom fonts and sizes
- Border and cutting guide options
- Comprehensive test coverage

### ✅ Phase 3 (Completed)
- **Automatic font scaling** - Text automatically scales down to fit within cards
- **Image support** - Add images to question and answer sides via `question_image` and `answer_image` fields
- **Color customization** - Control text color, background color, and border color
- **Template system** - 8 pre-configured templates:
  - `default` - Standard black on white
  - `classic` - Cream background with borders
  - `modern` - Minimal gray-blue design
  - `high-contrast` - Maximum readability
  - `pastel-blue`, `pastel-green`, `pastel-yellow` - Soft colored themes
  - `dark` - Dark mode for reduced eye strain

### ✅ Phase 5 (Completed)
- **Question numbers** - Optional `number` field in input files (CSV, JSON, YAML)
- Numbers are displayed in the top right corner of the answer side
- Supports both integer and string numbers (e.g., "1", "Q1", "1.a")
- Numbers are only displayed when present in the input data

### 🔜 Future
See `SPECIFICATION.md` for potential future features:
- Web interface for browser-based generation
- Advanced text formatting (bold, italic, lists)
- QR codes and external links
- Export to Anki/Quizlet formats

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

For detailed guidelines, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentation

- **[README.md](README.md)** - Main documentation (you are here)
- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute getting started guide
- **[EXAMPLES.md](EXAMPLES.md)** - Comprehensive usage examples
- **[SPECIFICATION.md](SPECIFICATION.md)** - Technical specification
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contributor guidelines
- **[CHANGELOG.md](CHANGELOG.md)** - Version history
- **[CLAUDE.md](CLAUDE.md)** - Context for AI assistants
- **[AGENTS.md](AGENTS.md)** - Specialized agent instructions
