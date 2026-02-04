# Changelog

All notable changes to the Flashcards PDF Generator project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-02-03

### Added

#### Phase 5: Question Numbers
- **Optional question number field** in input files (CSV, JSON, YAML)
- Question numbers displayed in top right corner of answer cards
- Support for both integer and string numbers (e.g., 1, "Q1", "1.a")
- Numbers only displayed when present in input data
- Gray color styling for numbers to distinguish from answer text
- Smaller font size (60% of base) for unobtrusive display
- Test suite for Phase 5 features (`test_phase5.py`)

### Changed
- Updated `Flashcard` dataclass with optional `number` field
- Modified parsers (CSV, JSON, YAML) to extract number field
- Enhanced `draw_card_text()` to accept and render card numbers
- Updated documentation (README.md, CLAUDE.md, CHANGELOG.md)

---

## [1.0.0] - 2024-02-02

### Added

#### Phase 1: Core Functionality
- Basic CSV input parsing with question/answer columns
- PDF generation using ReportLab
- 2x2 grid layout (4 cards per page)
- Two-sided printing with proper front/back alignment
- Command-line interface with Click
- Support for A4 and Letter paper sizes
- Portrait and landscape orientations
- Customizable font family and font size
- Optional card borders
- Proper margin and padding calculations
- UTF-8 support for international characters

#### Phase 2: Enhanced Features
- JSON input format support (array and object formats)
- YAML input format support (list and object formats)
- Auto-detection of input format by file extension
- Multiple layout options: 2, 4, 6, 8, and 9 cards per page
- Cutting guides option for precise card extraction
- Metadata support in JSON/YAML formats
- Comprehensive test suite with >95% coverage
- Example files for all input formats

#### Phase 3: Advanced Features
- **Automatic font scaling** to fit long text within cards
- Configurable minimum font size for scaling
- Option to disable auto-scaling (`--no-auto-scale`)
- **Image support** on flashcards
  - `question_image` field for front-side images
  - `answer_image` field for back-side images
  - Automatic image scaling and positioning
  - Support for PNG, JPG, GIF, BMP formats
- **Color customization**
  - Custom text color (RGB)
  - Custom background color (RGB)
  - Custom border color (RGB)
- **Template system** with 8 pre-configured styles:
  - `default` - Standard black on white
  - `classic` - Cream background with borders
  - `modern` - Minimal gray-blue design
  - `high-contrast` - Maximum readability
  - `pastel-blue` - Soft blue theme
  - `pastel-green` - Soft green theme
  - `pastel-yellow` - Soft yellow theme
  - `dark` - Dark mode with light text
- Template selection via `--template` CLI option
- Updated parsers to extract image paths from JSON/YAML

#### Phase 4: Polish & Documentation
- Package setup with `setup.py` for pip installation
- `__main__.py` for `python -m src` execution
- Comprehensive EXAMPLES.md with usage patterns
- CONTRIBUTING.md guide for contributors
- CHANGELOG.md (this file)
- MIT License
- Integration tests for end-to-end workflows
- QUICKSTART.md for new users
- Enhanced documentation throughout

### Changed
- Updated `draw_card_border()` to accept config for color customization
- Refactored `draw_card_text()` with separate functions:
  - `wrap_text_to_lines()` for text wrapping
  - `calculate_optimal_font_size()` for auto-scaling
- Enhanced `PrintConfig` with Phase 3 color and scaling options
- Updated `Flashcard` class with image path fields
- Improved error messages and validation

### Fixed
- Border color now respects configuration
- Text color properly applied from config
- Background color rendered before content
- Image rendering handles missing files gracefully

## [0.2.0] - Phase 2 Development

### Added
- JSON and YAML parser implementations
- Additional grid layouts (6, 8, 9 cards)
- Cutting guides feature
- Extended test coverage

## [0.1.0] - Phase 1 Initial Release

### Added
- Initial CSV parser
- Basic PDF generation
- 4-card layout
- CLI interface
- Core test suite

---

## Unreleased / Future Considerations

### Potential Features
- Web interface for browser-based generation
- Additional export formats (Anki, Quizlet)
- Spaced repetition scheduling hints
- QR codes linking to external resources
- Advanced text formatting (bold, italic, lists)
- Card rotation and custom alignments
- Batch processing of multiple input files
- PDF merging utilities
- Print preview functionality
- Custom CSS-like styling language

### Performance Improvements
- Parallel PDF page generation
- Image caching for repeated images
- Optimized font metrics calculation
- Lazy loading for large input files

### Known Limitations
- Images must be accessible at generation time
- Limited to standard fonts available in ReportLab
- No rich text formatting within cards
- Maximum practical card count depends on available memory

---

[1.1.0]: https://github.com/yourusername/flashcards/releases/tag/v1.1.0
[1.0.0]: https://github.com/yourusername/flashcards/releases/tag/v1.0.0
