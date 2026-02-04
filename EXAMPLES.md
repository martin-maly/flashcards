# Flashcards Usage Examples

This document provides comprehensive examples for using the flashcards PDF generator.

## Table of Contents
- [Basic Usage](#basic-usage)
- [Layout Options](#layout-options)
- [Styling and Templates](#styling-and-templates)
- [Images](#images)
- [Question Numbers](#question-numbers)
- [Advanced Examples](#advanced-examples)

## Basic Usage

### Generate from CSV
```bash
python -m src.main examples/sample_flashcards.csv -o output.pdf
```

### Generate from JSON
```bash
python -m src.main examples/sample_flashcards.json -o output.pdf
```

### Generate from YAML
```bash
python -m src.main examples/sample_flashcards.yaml -o output.pdf
```

## Layout Options

### 2 Cards Per Page (1×2)
Large cards, great for detailed content:
```bash
python -m src.main input.csv -o output.pdf -n 2
```

### 4 Cards Per Page (2×2) - Default
Balanced size, most common:
```bash
python -m src.main input.csv -o output.pdf -n 4
```

### 6 Cards Per Page (2×3)
Compact but readable:
```bash
python -m src.main input.csv -o output.pdf -n 6
```

### 9 Cards Per Page (3×3)
Maximum density:
```bash
python -m src.main input.csv -o output.pdf -n 9
```

### Landscape Orientation
Better for wide content:
```bash
python -m src.main input.csv -o output.pdf --orientation landscape -n 6
```

### Letter Size Paper (US Standard)
```bash
python -m src.main input.csv -o output.pdf -p letter
```

## Styling and Templates

### With Borders
Easier to see card boundaries:
```bash
python -m src.main input.csv -o output.pdf -b
```

### With Cutting Guides
Dashed lines for precise cutting:
```bash
python -m src.main input.csv -o output.pdf -g
```

### Both Borders and Guides
```bash
python -m src.main input.csv -o output.pdf -b -g
```

### Using Templates

Classic style (cream background):
```bash
python -m src.main input.csv -o output.pdf --template classic
```

Modern minimal:
```bash
python -m src.main input.csv -o output.pdf --template modern
```

High contrast (maximum readability):
```bash
python -m src.main input.csv -o output.pdf --template high-contrast
```

Pastel themes:
```bash
python -m src.main input.csv -o output.pdf --template pastel-blue
python -m src.main input.csv -o output.pdf --template pastel-green
python -m src.main input.csv -o output.pdf --template pastel-yellow
```

Dark mode (light text on dark background):
```bash
python -m src.main input.csv -o output.pdf --template dark
```

## Font Options

### Larger Font Size
```bash
python -m src.main input.csv -o output.pdf -f 16
```

### Different Font Family
```bash
python -m src.main input.csv -o output.pdf --font "Times-Roman"
```

### Disable Auto-Scaling
Prevent automatic font size reduction:
```bash
python -m src.main input.csv -o output.pdf --no-auto-scale
```

## Images

### JSON with Images
Create a JSON file with image paths:

```json
[
  {
    "question": "What country is this?",
    "question_image": "images/flag.png",
    "answer": "France"
  },
  {
    "question": "Solve this diagram",
    "question_image": "images/problem.png",
    "answer": "Solution",
    "answer_image": "images/solution.png"
  }
]
```

Then generate:
```bash
python -m src.main flashcards_with_images.json -o output.pdf
```

### YAML with Images
```yaml
- question: "Identify this plant"
  question_image: "images/plant1.jpg"
  answer: "Oak tree"

- question: "Math problem"
  question_image: "images/equation.png"
  answer: "x = 42"
  answer_image: "images/solution.png"
```

## Question Numbers

Add optional question numbers to track card order. Numbers appear in the top right corner of the answer side.

### JSON with Numbers
```json
[
  {
    "number": 1,
    "question": "What is the capital of France?",
    "answer": "Paris"
  },
  {
    "number": 2,
    "question": "What is 2 + 2?",
    "answer": "4"
  }
]
```

### CSV with Numbers
```csv
number,question,answer
1,What is the capital of France?,Paris
2,What is 2 + 2?,4
```

### YAML with Numbers
```yaml
- number: 1
  question: What is the capital of France?
  answer: Paris

- number: 2
  question: What is 2 + 2?
  answer: "4"
```

### Generate with Numbers
```bash
python -m src.main examples/sample_with_numbers.json -o output.pdf
```

Numbers support strings as well as integers:
```json
[
  {"number": "Q1", "question": "First question", "answer": "First answer"},
  {"number": "1.a", "question": "Sub-question", "answer": "Sub-answer"}
]
```

## Advanced Examples

### Language Learning Cards
```bash
# Large cards with classic style
python -m src.main spanish_vocab.csv -o spanish.pdf -n 2 --template classic -f 14
```

### Math Flashcards with Diagrams
```bash
# High contrast for clarity, with cutting guides
python -m src.main math_problems.json -o math.pdf --template high-contrast -g
```

### Study Cards for Printing
```bash
# 6 cards per page, borders and guides, landscape
python -m src.main biology.yaml -o biology.pdf -n 6 -b -g --orientation landscape
```

### Quick Reference Cards
```bash
# Maximum cards per page, modern style
python -m src.main quick_ref.csv -o reference.pdf -n 9 --template modern
```

### Accessible Cards
```bash
# Large text, high contrast, with borders
python -m src.main accessible.csv -o accessible.pdf -n 2 --template high-contrast -f 18 -b
```

## Tips and Best Practices

### For Best Print Quality
1. Use high-resolution images (300 DPI recommended)
2. Keep text concise - auto-scaling has limits
3. Test with 1-2 pages before printing full set
4. Use cutting guides (-g) for precise cuts

### For Different Study Materials
- **Vocabulary**: 4-6 cards per page, larger font
- **Formulas/Equations**: Include images, use high-contrast
- **Quick Facts**: 9 cards per page for maximum density
- **Detailed Content**: 2 cards per page with images

### Template Selection Guide
- **default**: Clean, professional, best for most uses
- **classic**: Traditional look, great for humanities
- **modern**: Sleek, minimal, good for tech topics
- **high-contrast**: Best for low-light studying or vision needs
- **pastel-***: Easier on eyes, good for long study sessions
- **dark**: Reduces eye strain, saves printer ink

### File Organization
```bash
# Organize by subject
python -m src.main subjects/math.csv -o output/math_flashcards.pdf --template pastel-blue
python -m src.main subjects/history.yaml -o output/history_flashcards.pdf --template classic
python -m src.main subjects/vocab.json -o output/vocab_flashcards.pdf --template modern
```

## Troubleshooting

### Text Too Small
```bash
# Increase base font size or use fewer cards per page
python -m src.main input.csv -o output.pdf -f 14 -n 4
```

### Text Overflowing
```bash
# Auto-scaling should handle this, but you can reduce cards per page
python -m src.main input.csv -o output.pdf -n 2
```

### Images Not Showing
- Check image paths are correct (relative to current directory)
- Ensure image files exist
- Supported formats: PNG, JPG, GIF, BMP

### Alignment Issues After Printing
- Ensure printer is set to "Actual size" (100%)
- Don't use "Fit to page" option
- Use cutting guides (-g) for better accuracy
