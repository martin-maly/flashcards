"""Command-line interface for flashcards PDF generator."""

import sys
from pathlib import Path

import click

from src.config import PrintConfig
from src.generator import generate_pdf
from src.parser import parse_file
from src.templates import apply_template, get_available_templates


@click.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option(
    "-o",
    "--output",
    "output_file",
    default="flashcards.pdf",
    help="Output PDF file path (default: flashcards.pdf)",
)
@click.option(
    "-n",
    "--cards-per-page",
    type=click.Choice(["2", "4", "6", "8", "9"]),
    default="4",
    help="Number of cards per page (default: 4)",
)
@click.option(
    "-p",
    "--paper",
    type=click.Choice(["a4", "letter"]),
    default="a4",
    help="Paper size (default: a4)",
)
@click.option(
    "-f",
    "--font-size",
    type=int,
    default=12,
    help="Font size in points (default: 12)",
)
@click.option(
    "-b",
    "--with-borders",
    is_flag=True,
    help="Include card borders",
)
@click.option(
    "-g",
    "--with-guides",
    is_flag=True,
    help="Include cutting guides",
)
@click.option(
    "--orientation",
    type=click.Choice(["portrait", "landscape"]),
    default="portrait",
    help="Page orientation (default: portrait)",
)
@click.option(
    "--font",
    "font_family",
    default="Helvetica",
    help="Font family (default: Helvetica)",
)
@click.option(
    "--template",
    "template",
    type=click.Choice(list(get_available_templates().keys())),
    help="Use a pre-configured template",
)
@click.option(
    "--no-auto-scale",
    is_flag=True,
    help="Disable automatic font scaling",
)
def main(
    input_file: str,
    output_file: str,
    cards_per_page: str,
    paper: str,
    font_size: int,
    with_borders: bool,
    with_guides: bool,
    orientation: str,
    font_family: str,
    template: str,
    no_auto_scale: bool,
):
    """
    Generate a two-sided PDF with flashcards from an input file.

    INPUT_FILE can be CSV, JSON, or YAML format with 'question' and 'answer' fields.
    """
    try:
        # Parse input file (auto-detect format)
        click.echo(f"Reading flashcards from {input_file}...")
        flashcards = parse_file(input_file)
        click.echo(f"Loaded {len(flashcards)} flashcards")

        # Create configuration
        config = PrintConfig(
            paper_size=paper,
            cards_per_page=int(cards_per_page),
            orientation=orientation,
            font_family=font_family,
            font_size=font_size,
            show_borders=with_borders,
            show_guides=with_guides,
            auto_scale_font=not no_auto_scale,
        )

        # Apply template if specified
        if template:
            config = apply_template(config, template)
            click.echo(f"Applied template: {template}")

        # Generate PDF
        click.echo(f"Generating PDF with {cards_per_page} cards per page...")
        generate_pdf(flashcards, output_file, config)

        click.echo(f"✓ PDF generated successfully: {output_file}")

    except FileNotFoundError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Unexpected error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
