"""Setup script for flashcards package."""

from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="flashcards-pdf",
    version="1.0.0",
    author="Martin Maly",
    author_email="martin@zapisnik.net",
    description="Generate two-sided PDF flashcards for studying",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/flashcards",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Topic :: Education",
        "Topic :: Printing",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "reportlab>=4.0.0",
        "click>=8.1.0",
        "PyYAML>=6.0.0",
        "Pillow>=10.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "pylint>=3.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "flashcards=src.main:main",
        ],
    },
    include_package_data=True,
    keywords="flashcards pdf education studying learning printing",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/flashcards/issues",
        "Source": "https://github.com/yourusername/flashcards",
        "Documentation": "https://github.com/yourusername/flashcards/blob/main/README.md",
    },
)
