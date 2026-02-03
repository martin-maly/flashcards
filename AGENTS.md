# Agent Instructions: Flashcards PDF Generator

This document provides specialized instructions for AI agents working on specific tasks in this codebase. Each section is a self-contained guide for a particular type of work.

## Table of Contents
- [Bug Fix Agent](#bug-fix-agent)
- [Feature Addition Agent](#feature-addition-agent)
- [Testing Agent](#testing-agent)
- [Documentation Agent](#documentation-agent)
- [Refactoring Agent](#refactoring-agent)
- [Performance Optimization Agent](#performance-optimization-agent)

---

## Bug Fix Agent

### Prerequisites
1. Read CLAUDE.md for project context
2. Reproduce the bug with provided steps
3. Check existing tests to understand expected behavior

### Process

#### 1. Understand the Bug
```bash
# Run relevant tests
pytest tests/test_<module>.py -v

# Check git history for the affected code
git log --oneline -- src/<module>.py
```

#### 2. Create Failing Test
Before fixing, add a test that reproduces the bug:

```python
def test_bugfix_<brief_description>():
    """Test that reproduces issue #123."""
    # Arrange - Set up conditions that trigger bug

    # Act - Perform action that causes bug

    # Assert - Should fail before fix, pass after
```

#### 3. Fix the Bug
- Locate the buggy code using test traceback
- Make minimal changes to fix the issue
- Avoid refactoring during bug fixes (separate PR)

#### 4. Verify Fix
```bash
# Run the specific test
pytest tests/test_<module>.py::test_bugfix_<name> -v

# Run full test suite
pytest tests/ -v

# Check coverage didn't drop
pytest --cov=src tests/
```

#### 5. Document
- Add comment explaining the fix if non-obvious
- Update CHANGELOG.md under "Fixed" section
- Reference issue number in commit message

### Common Bug Categories

**Coordinate/Layout Issues**
- Check `src/layout.py::get_card_geometry()`
- Verify bottom-left origin calculations
- Test with different paper sizes and orientations

**Parser Issues**
- Check encoding (should be UTF-8)
- Verify field validation in `__post_init__()`
- Test with edge cases (empty fields, special characters)

**PDF Generation Issues**
- Check `mm_to_points()` conversions
- Verify canvas state (color, font) before drawing
- Test with different card counts (1 card, full page, multiple pages)

**Color/Template Issues**
- Verify RGB values are 0-1 range
- Check template application order
- Test with all 8 templates

---

## Feature Addition Agent

### Prerequisites
1. Read SPECIFICATION.md to understand project scope
2. Check if feature aligns with project goals
3. Review CONTRIBUTING.md for guidelines

### Process

#### 1. Design Phase
Create a design document (can be a comment or issue):
- **Feature**: Brief description
- **Motivation**: Why is this needed?
- **API**: How will users interact with it?
- **Implementation**: High-level approach
- **Tests**: How to validate it works
- **Docs**: What documentation needs updates

#### 2. Implementation Checklist

```markdown
- [ ] Add feature to appropriate module
- [ ] Add CLI option (if user-facing)
- [ ] Add configuration option (if applicable)
- [ ] Write unit tests
- [ ] Write integration test
- [ ] Update README.md
- [ ] Update EXAMPLES.md
- [ ] Update CHANGELOG.md
- [ ] Update docstrings
```

#### 3. Module Selection Guide

**New layout option** → `src/layout.py`
- Add to `GRID_LAYOUTS` dict
- Update validation in `src/config.py`

**New template** → `src/templates.py`
- Add to `TEMPLATES` dict
- Test with integration test

**New input format** → `src/parser.py`
- Create `parse_<format>()` function
- Update `parse_file()` to detect extension
- Add to file extension validation

**New PDF feature** → `src/generator.py`
- Add helper function if complex
- Update `draw_card_text()` or `generate_pdf()`
- Consider performance impact

**New CLI option** → `src/main.py`
- Add `@click.option()` decorator
- Update function signature
- Pass to config or apply to config

#### 4. Testing Requirements

**Minimum tests for new feature**:
1. Test with valid input (happy path)
2. Test with invalid input (error handling)
3. Test with edge cases (boundary conditions)
4. Integration test (end-to-end workflow)

**Example test structure**:
```python
# Unit test
def test_new_feature_with_valid_input():
    result = new_feature(valid_input)
    assert result == expected

# Error handling
def test_new_feature_with_invalid_input():
    with pytest.raises(ValueError, match="specific error"):
        new_feature(invalid_input)

# Integration test
def test_new_feature_workflow():
    flashcards = parse_file("input.csv")
    config = PrintConfig(new_feature_option=True)
    generate_pdf(flashcards, "output.pdf", config)
    assert Path("output.pdf").exists()
```

---

## Testing Agent

### Objective
Increase test coverage and ensure robustness.

### Coverage Analysis

```bash
# Generate coverage report
pytest --cov=src --cov-report=html tests/

# Open report
open htmlcov/index.html

# Find untested lines
pytest --cov=src --cov-report=term-missing tests/
```

### Test Categories to Add

#### 1. Edge Cases
```python
# Empty inputs
def test_parse_csv_empty_file()

# Single item
def test_generate_pdf_single_card()

# Maximum items
def test_parse_large_csv()  # 10,000+ cards

# Boundary values
def test_font_size_minimum()
def test_font_size_maximum()
```

#### 2. Error Conditions
```python
# Missing files
def test_parse_nonexistent_file()

# Invalid data
def test_parse_csv_missing_headers()
def test_parse_json_malformed()

# Invalid config
def test_config_invalid_paper_size()
def test_config_negative_margin()
```

#### 3. Integration Tests
```python
# Complete workflows
def test_csv_to_pdf_workflow()
def test_json_with_images_workflow()
def test_template_application_workflow()

# Multiple configurations
def test_all_layouts_workflow()
def test_all_templates_workflow()
```

#### 4. Regression Tests
When bugs are fixed, add:
```python
def test_regression_issue_<number>():
    """Ensure issue #<number> doesn't regress."""
    # Reproduce original bug conditions
    # Assert fix still works
```

### Test Data Management

**Use fixtures for common data**:
```python
@pytest.fixture
def sample_flashcards():
    return [
        Flashcard("Q1", "A1"),
        Flashcard("Q2", "A2"),
    ]

@pytest.fixture
def sample_config():
    return PrintConfig(cards_per_page=4)
```

**Use temp files properly**:
```python
with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
    # Write test data
    temp_path = f.name

try:
    # Run test
finally:
    Path(temp_path).unlink()  # Always clean up
```

---

## Documentation Agent

### Objective
Keep documentation accurate, complete, and user-friendly.

### Documentation Locations

| Document | Purpose | Update When |
|----------|---------|-------------|
| README.md | Main docs | New features, CLI changes |
| EXAMPLES.md | Usage examples | New options, workflows |
| QUICKSTART.md | Getting started | Installation changes |
| CONTRIBUTING.md | Developer guide | Process changes |
| CHANGELOG.md | Version history | Every change |
| SPECIFICATION.md | Requirements | Scope changes |
| CLAUDE.md | AI context | Architecture changes |
| AGENTS.md | This file | New agent types needed |

### Documentation Standards

#### Docstrings
Use Google style:
```python
def function_name(param: str, config: Config) -> Result:
    """
    One-line summary ending with period.

    Longer description if needed. Explain purpose, not implementation.
    Describe any important behavior or side effects.

    Args:
        param: Description of param (no type, that's in signature)
        config: Description of config

    Returns:
        Description of return value

    Raises:
        ValueError: When and why raised
        FileNotFoundError: When and why raised

    Example:
        >>> result = function_name("input", config)
        >>> print(result.output)
        'expected'
    """
```

#### CLI Help Text
Keep concise:
```python
@click.option(
    "--option-name",
    help="Brief description (default: value)",  # 50 chars max
)
```

#### README Updates

**Adding a feature**:
1. Add to Features list (bullet point)
2. Add CLI option to Command Line Options table
3. Add example to Examples section
4. Update Installation if dependencies added

**Breaking change**:
1. Add to README with warning
2. Update CHANGELOG.md with "Breaking" section
3. Update EXAMPLES.md to show new way

#### EXAMPLES.md Pattern

For each new feature, add:
```markdown
### Feature Name

Brief description of what it does.

#### Basic Usage
\`\`\`bash
python -m src.main input.csv -o output.pdf --new-option
\`\`\`

#### Advanced Usage
\`\`\`bash
python -m src.main input.csv -o output.pdf --new-option value --other-option
\`\`\`

#### Tips
- When to use this feature
- Common pitfalls to avoid
```

---

## Refactoring Agent

### Objective
Improve code quality without changing behavior.

### Rules
1. **Tests must pass before and after** - Run full suite
2. **One refactoring at a time** - Don't mix rename + restructure
3. **Preserve public API** - Don't break existing usage
4. **Update docs** - If signatures change

### Common Refactoring Patterns

#### Extract Function
When a function is too long:
```python
# Before
def generate_pdf(cards, output, config):
    # 200 lines of code

# After
def generate_pdf(cards, output, config):
    layout = _calculate_layout(config)
    canvas = _create_canvas(output, layout)
    _render_pages(canvas, cards, layout, config)
    canvas.save()

def _calculate_layout(config):
    # 20 lines

def _create_canvas(output, layout):
    # 10 lines

def _render_pages(canvas, cards, layout, config):
    # 100 lines
```

#### Consolidate Duplicate Code
```python
# Before
def parse_json(file_path):
    # 50 lines
    flashcards = []
    for data in cards_data:
        q = data.get("question", "").strip()
        a = data.get("answer", "").strip()
        # validation...
        flashcards.append(Flashcard(q, a))

def parse_yaml(file_path):
    # 50 lines (90% same as above)
    flashcards = []
    for data in cards_data:
        q = data.get("question", "").strip()
        a = data.get("answer", "").strip()
        # validation...
        flashcards.append(Flashcard(q, a))

# After
def _extract_flashcards(cards_data):
    """Extract flashcards from parsed data."""
    flashcards = []
    for data in cards_data:
        q = data.get("question", "").strip()
        a = data.get("answer", "").strip()
        # validation...
        flashcards.append(Flashcard(q, a))
    return flashcards

def parse_json(file_path):
    # 20 lines - just JSON loading
    cards_data = json.load(f)
    return _extract_flashcards(cards_data)

def parse_yaml(file_path):
    # 20 lines - just YAML loading
    cards_data = yaml.safe_load(f)
    return _extract_flashcards(cards_data)
```

#### Improve Naming
```python
# Before
def calc(x, y, c):
    return x + y * c

# After
def calculate_card_position(margin, card_size, card_index):
    return margin + card_size * card_index
```

### Refactoring Checklist
```markdown
- [ ] Run tests before refactoring
- [ ] Make small, incremental changes
- [ ] Run tests after each change
- [ ] Update docstrings if needed
- [ ] Update type hints if needed
- [ ] Check no public API changed
- [ ] Update CHANGELOG.md (under "Changed")
- [ ] Run linter: `pylint src/`
- [ ] Run formatter: `black src/`
```

---

## Performance Optimization Agent

### Objective
Improve execution speed or memory usage without breaking functionality.

### Profiling First

**Never optimize without measuring**:

```bash
# Profile the application
python -m cProfile -s cumulative -m src.main input.csv -o output.pdf

# Or use line profiler for specific functions
pip install line_profiler
kernprof -l -v src/generator.py
```

### Optimization Opportunities

#### 1. Image Caching
**Problem**: Same image loaded multiple times.

**Solution**:
```python
# src/generator.py
_image_cache = {}

def _load_image_cached(image_path):
    if image_path not in _image_cache:
        _image_cache[image_path] = PILImage.open(image_path)
    return _image_cache[image_path]
```

#### 2. Font Metrics Caching
**Problem**: `stringWidth()` called repeatedly for same text.

**Solution**:
```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def _cached_string_width(text, font_family, font_size):
    # Note: Requires canvas for measurement
    # May need global canvas or restructuring
    return canvas.stringWidth(text, font_family, font_size)
```

#### 3. Batch Processing
**Problem**: Processing files one at a time.

**Solution**:
```python
def generate_multiple_pdfs(input_files, output_dir, config):
    """Generate PDFs for multiple input files."""
    for input_file in input_files:
        flashcards = parse_file(input_file)
        output_name = Path(input_file).stem + ".pdf"
        output_path = Path(output_dir) / output_name
        generate_pdf(flashcards, str(output_path), config)
```

#### 4. Lazy Loading
**Problem**: Loading all flashcards into memory.

**Solution** (for very large files):
```python
def parse_csv_generator(file_path):
    """Yield flashcards one at a time."""
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield Flashcard(row["question"], row["answer"])
```

### Performance Testing

Add benchmarks:
```python
def test_performance_large_dataset():
    """Ensure performance is acceptable for large datasets."""
    import time

    # Generate 1000 flashcards
    flashcards = [Flashcard(f"Q{i}", f"A{i}") for i in range(1000)]

    start = time.time()
    generate_pdf(flashcards, "output.pdf", PrintConfig())
    elapsed = time.time() - start

    assert elapsed < 10.0, f"Generation took {elapsed}s, expected <10s"
```

### Memory Profiling

```bash
# Check memory usage
pip install memory_profiler
python -m memory_profiler -m src.main large_input.csv -o output.pdf
```

### Optimization Checklist
```markdown
- [ ] Profile before optimizing
- [ ] Identify actual bottleneck
- [ ] Benchmark current performance
- [ ] Implement optimization
- [ ] Benchmark new performance
- [ ] Verify tests still pass
- [ ] Document performance improvement in commit
- [ ] Update CHANGELOG.md if significant
```

---

## General Agent Guidelines

### Before Starting Any Task

1. **Read context**:
   - CLAUDE.md for architecture
   - SPECIFICATION.md for requirements
   - CONTRIBUTING.md for process

2. **Understand current state**:
   ```bash
   git status
   git log --oneline -10
   pytest tests/ -v
   ```

3. **Create branch**:
   ```bash
   git checkout -b <agent-type>/<brief-description>
   ```

### During Work

1. **Commit frequently** with clear messages:
   ```bash
   git commit -m "<agent>: Brief description

   - Detail 1
   - Detail 2"
   ```

2. **Run tests often**:
   ```bash
   pytest tests/ -v
   ```

3. **Check code quality**:
   ```bash
   black src/ tests/
   pylint src/
   ```

### After Completing Task

1. **Final test run**:
   ```bash
   pytest tests/ -v --cov=src --cov-report=term-missing
   ```

2. **Update documentation**:
   - CHANGELOG.md (always)
   - README.md (if user-facing)
   - Docstrings (if API changed)

3. **Create clear commit**:
   ```bash
   git add .
   git commit -m "<agent>: Summary of work"
   ```

4. **Report results**:
   - What was done
   - Tests passed/coverage
   - Any issues encountered
   - Recommendations for follow-up

---

## Agent Communication Protocol

When multiple agents work in sequence:

### Handoff Format
```markdown
## Agent: <Type>
**Task**: <What was requested>
**Status**: Complete / Partial / Blocked
**Changes**: <Files modified>
**Tests**: <Pass/Fail, coverage %>
**Notes**: <Important information for next agent>
**Next**: <Recommended next steps>
```

### Example Handoff
```markdown
## Agent: Feature Addition
**Task**: Add A5 paper size support
**Status**: Complete
**Changes**:
- src/layout.py (added A5 to PAPER_SIZES)
- src/config.py (updated Literal type)
- tests/test_layout.py (added test_a5_paper_size)
**Tests**: All pass, coverage 96%
**Notes**: A5 size is 148x210mm. Tested with 4 and 6 card layouts.
**Next**: Update README.md with A5 option in paper size list
```

---

**Last Updated**: 2024-02-02
**Maintained By**: Development team
