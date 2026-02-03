"""Template system for pre-configured flashcard styles."""

from typing import Dict, Optional, Tuple
from src.config import PrintConfig


# Template definitions
TEMPLATES: Dict[str, Dict] = {
    "default": {
        "description": "Standard black text on white background",
        "background_color": None,
        "text_color": (0, 0, 0),
        "border_color": (0.7, 0.7, 0.7),
        "show_borders": False,
    },
    "classic": {
        "description": "Classic style with borders",
        "background_color": (0.98, 0.97, 0.95),  # Cream
        "text_color": (0.2, 0.2, 0.2),  # Dark gray
        "border_color": (0.4, 0.4, 0.4),
        "show_borders": True,
    },
    "modern": {
        "description": "Modern minimal design",
        "background_color": (0.95, 0.95, 0.97),  # Light gray-blue
        "text_color": (0.1, 0.1, 0.15),  # Almost black with blue tint
        "border_color": (0.6, 0.6, 0.7),
        "show_borders": False,
    },
    "high-contrast": {
        "description": "High contrast for better visibility",
        "background_color": (1, 1, 1),  # Pure white
        "text_color": (0, 0, 0),  # Pure black
        "border_color": (0, 0, 0),
        "show_borders": True,
    },
    "pastel-blue": {
        "description": "Soft pastel blue theme",
        "background_color": (0.85, 0.92, 0.98),  # Light blue
        "text_color": (0.1, 0.2, 0.4),  # Dark blue
        "border_color": (0.5, 0.6, 0.8),
        "show_borders": True,
    },
    "pastel-green": {
        "description": "Soft pastel green theme",
        "background_color": (0.85, 0.97, 0.88),  # Light green
        "text_color": (0.1, 0.3, 0.15),  # Dark green
        "border_color": (0.4, 0.7, 0.5),
        "show_borders": True,
    },
    "pastel-yellow": {
        "description": "Soft pastel yellow theme",
        "background_color": (1.0, 0.98, 0.85),  # Light yellow
        "text_color": (0.3, 0.25, 0.1),  # Dark brown/yellow
        "border_color": (0.8, 0.7, 0.4),
        "show_borders": True,
    },
    "dark": {
        "description": "Dark mode for reduced eye strain",
        "background_color": (0.15, 0.15, 0.2),  # Dark gray-blue
        "text_color": (0.95, 0.95, 0.97),  # Light gray
        "border_color": (0.4, 0.4, 0.5),
        "show_borders": True,
    },
}


def get_available_templates() -> Dict[str, str]:
    """
    Get list of available templates with descriptions.

    Returns:
        Dictionary mapping template names to descriptions
    """
    return {name: template["description"] for name, template in TEMPLATES.items()}


def apply_template(config: PrintConfig, template_name: str) -> PrintConfig:
    """
    Apply a template to a PrintConfig object.

    Args:
        config: Existing PrintConfig object
        template_name: Name of template to apply

    Returns:
        Updated PrintConfig object

    Raises:
        ValueError: If template name is not recognized
    """
    if template_name not in TEMPLATES:
        available = ", ".join(TEMPLATES.keys())
        raise ValueError(f"Unknown template: {template_name}. Available templates: {available}")

    template = TEMPLATES[template_name]

    # Update config with template settings
    config.background_color = template["background_color"]
    config.text_color = template["text_color"]
    config.border_color = template["border_color"]
    config.show_borders = template["show_borders"]

    return config


def create_config_from_template(template_name: str, **kwargs) -> PrintConfig:
    """
    Create a new PrintConfig with a template applied.

    Args:
        template_name: Name of template to use
        **kwargs: Additional config parameters to override

    Returns:
        New PrintConfig object with template applied

    Raises:
        ValueError: If template name is not recognized
    """
    if template_name not in TEMPLATES:
        available = ", ".join(TEMPLATES.keys())
        raise ValueError(f"Unknown template: {template_name}. Available templates: {available}")

    # Create config with any provided overrides
    config = PrintConfig(**kwargs)

    # Apply template
    return apply_template(config, template_name)
