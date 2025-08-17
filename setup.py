"""Setup configuration for edinet-xbrl-parser."""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="edinet-xbrl-parser",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python library for parsing XBRL files from EDINET",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/edinet-xbrl-parser",
    packages=find_packages(exclude=["tests", "tests.*"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Typing :: Typed",
    ],
    python_requires=">=3.8",
    install_requires=[
        "lxml>=4.9.0",
        "pydantic>=2.0.0",
        "python-dateutil>=2.8.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "pytest-mock>=3.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
            "types-python-dateutil",
        ],
    },
    keywords="edinet xbrl parser financial japan",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/edinet-xbrl-parser/issues",
        "Source": "https://github.com/yourusername/edinet-xbrl-parser",
    },
)