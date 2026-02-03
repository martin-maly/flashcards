# Contributing to Flashcards PDF Generator

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## How to Contribute

### Reporting Bugs

Before creating a bug report:
1. Check if the issue already exists in the issue tracker
2. Test with the latest version
3. Gather relevant information (OS, Python version, error messages)

When reporting a bug, include:
- Clear, descriptive title
- Steps to reproduce
- Expected behavior vs actual behavior
- Error messages and stack traces
- Sample input files if relevant
- Screenshots for visual issues

### Suggesting Enhancements

Enhancement suggestions are welcome! Include:
- Clear description of the proposed feature
- Use cases and benefits
- Possible implementation approach
- Examples of similar features in other tools

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following the code style guidelines
3. **Add tests** for new functionality
4. **Update documentation** (README, EXAMPLES, docstrings)
5. **Run the test suite** and ensure it passes
6. **Submit a pull request** with a clear description

## Development Setup

### Initial Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/flashcards.git
cd flashcards

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black pylint
```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src --cov-report=term-missing tests/

# Run specific test file
pytest tests/test_generator.py

# Run specific test
pytest tests/test_generator.py::test_generate_pdf_basic
```

### Code Quality

```bash
# Format code with black
black src/ tests/

# Check formatting
black --check src/ tests/

# Lint code
pylint src/

# Type checking (if implementing)
mypy src/
```

## Code Style Guidelines

### Python Style

- Follow PEP 8
- Use Black formatter with default settings
- Maximum line length: 100 characters (Black default)
- Use type hints for function signatures
- Write descriptive variable names

### Docstrings

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function.

    Longer description if needed, explaining the function's
    purpose and behavior.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When and why this is raised
    """
    pass
```

### Testing

- Write tests for all new features
- Aim for >90% code coverage
- Use descriptive test names: `test_<what>_<condition>_<expected>`
- Include edge cases and error conditions
- Use pytest fixtures for common setup

Example test structure:
```python
def test_feature_with_valid_input():
    """Test that feature works with valid input."""
    # Arrange
    input_data = create_test_data()

    # Act
    result = function_under_test(input_data)

    # Assert
    assert result == expected_value
    assert some_condition_is_true
```

## Project Structure

```
flashcards/
├── src/                    # Source code
│   ├── __init__.py
│   ├── __main__.py        # Entry point for python -m src
│   ├── main.py            # CLI implementation
│   ├── parser.py          # Input parsers
│   ├── generator.py       # PDF generation
│   ├── layout.py          # Layout calculations
│   ├── config.py          # Configuration classes
│   └── templates.py       # Template system
├── tests/                 # Test files
│   ├── test_*.py         # Mirror src/ structure
│   └── fixtures/         # Test data files
├── examples/             # Example input files
├── docs/                 # Additional documentation
├── README.md             # Main documentation
├── SPECIFICATION.md      # Technical specification
├── EXAMPLES.md          # Usage examples
├── CONTRIBUTING.md      # This file
├── CHANGELOG.md         # Version history
├── requirements.txt     # Dependencies
└── setup.py            # Package configuration
```

## Adding New Features

### Before Starting

1. Open an issue to discuss the feature
2. Get feedback from maintainers
3. Ensure it aligns with project goals

### Implementation Process

1. **Create a branch**: `git checkout -b feature/feature-name`
2. **Implement the feature**:
   - Add code to appropriate module
   - Follow existing patterns
   - Add type hints
   - Write docstrings
3. **Add tests**:
   - Unit tests for new functions
   - Integration tests if needed
   - Edge case coverage
4. **Update documentation**:
   - README if user-facing
   - EXAMPLES if adding options
   - Docstrings for all functions
5. **Test thoroughly**:
   ```bash
   pytest tests/
   black src/ tests/
   pylint src/
   ```
6. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: brief description

   - Detailed point 1
   - Detailed point 2
   - Related to issue #123"
   ```
7. **Push and create PR**:
   ```bash
   git push origin feature/feature-name
   ```

## Areas for Contribution

### High Priority

- Additional template styles
- More comprehensive error messages
- Performance optimizations
- Better image handling (rotation, cropping)

### Medium Priority

- Additional paper sizes
- Custom color schemes via config files
- Font family validation
- Export statistics (cards generated, etc.)

### Low Priority / Ideas

- Web interface
- Anki export format
- Spaced repetition hints
- QR codes on cards

## Testing Guidelines

### Test Categories

1. **Unit Tests**: Test individual functions
2. **Integration Tests**: Test component interactions
3. **End-to-End Tests**: Test complete workflows

### Coverage Goals

- New features: 95%+ coverage
- Bug fixes: Add test reproducing the bug
- Refactoring: Maintain or improve coverage

### Test Data

- Use temp files for output
- Clean up after tests
- Include fixtures for common test data
- Test with various input sizes

## Documentation

### When to Update Docs

- Adding CLI options → README and EXAMPLES
- New features → README, EXAMPLES, docstrings
- Breaking changes → README, CHANGELOG
- Bug fixes → CHANGELOG

### Documentation Style

- Clear, concise language
- Code examples for new features
- Screenshots for UI changes
- Link to related documentation

## Release Process

(For maintainers)

1. Update version in `setup.py` and `src/__init__.py`
2. Update CHANGELOG.md
3. Run full test suite
4. Create git tag: `git tag -a v1.0.0 -m "Release 1.0.0"`
5. Push tag: `git push origin v1.0.0`
6. Create GitHub release with changelog
7. Build and upload to PyPI (if applicable)

## Getting Help

- Open an issue for questions
- Check existing issues and PRs
- Read documentation thoroughly
- Ask specific questions with examples

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Thanked in commit messages

Thank you for contributing! 🎉
