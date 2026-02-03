# Quick Start Guide

Get started with Flashcards PDF Generator in 5 minutes!

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/flashcards.git
cd flashcards

# Install dependencies
pip install -r requirements.txt
```

## Your First Flashcards

### 1. Create a CSV file

Create `my_flashcards.csv`:
```csv
question,answer
What is 2+2?,4
What is the capital of France?,Paris
Who wrote Hamlet?,William Shakespeare
```

### 2. Generate PDF

```bash
python -m src.main my_flashcards.csv -o output.pdf
```

### 3. Print and Cut

- Print the PDF double-sided (flip on long edge)
- Cut along card boundaries
- Study!

## Common Use Cases

### Language Learning

```bash
# Large cards with classic style
python -m src.main vocabulary.csv -o vocab.pdf -n 2 --template classic
```

### Quick Reference Cards

```bash
# Maximum cards per page
python -m src.main formulas.csv -o formulas.pdf -n 9
```

### Study Cards with Images

Create `visual_cards.json`:
```json
[
  {
    "question": "Identify this",
    "question_image": "images/photo.jpg",
    "answer": "Answer here"
  }
]
```

Generate:
```bash
python -m src.main visual_cards.json -o output.pdf
```

## Essential Options

| Option | Description | Example |
|--------|-------------|---------|
| `-n` | Cards per page (2,4,6,8,9) | `-n 6` |
| `-b` | Add borders | `-b` |
| `-g` | Add cutting guides | `-g` |
| `--template` | Use style template | `--template modern` |
| `-f` | Font size | `-f 16` |

## Tips

1. **Start simple**: Use 4 cards per page (default) first
2. **Add guides**: Use `-g` for easier cutting
3. **Try templates**: Experiment with `--template classic` or `--template pastel-blue`
4. **Test print**: Print one page first to check alignment

## Next Steps

- Read [EXAMPLES.md](EXAMPLES.md) for detailed usage
- See [README.md](README.md) for all features
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

## Troubleshooting

**Text too small?**
```bash
python -m src.main input.csv -o output.pdf -f 14 -n 4
```

**Need borders for cutting?**
```bash
python -m src.main input.csv -o output.pdf -b -g
```

**Want colored cards?**
```bash
python -m src.main input.csv -o output.pdf --template pastel-blue
```

Happy studying! 📚
