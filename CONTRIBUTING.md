# Contributing to EDINET XBRL Parser

Thank you for your interest in contributing to EDINET XBRL Parser! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Issues

If you find a bug or have a feature request, please create an issue on GitHub:

1. Check if the issue already exists
2. Create a new issue with a clear title and description
3. Include sample XBRL files or code to reproduce the issue if applicable

### Pull Requests

1. Fork the repository
2. Create a new branch for your feature or bugfix
3. Write tests for your changes
4. Ensure all tests pass
5. Submit a pull request with a clear description of your changes

### Development Setup

1. Clone your fork:
```bash
git clone https://github.com/yourusername/edinet-xbrl-parser.git
cd edinet-xbrl-parser
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -e ".[dev]"
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=edinet_xbrl_parser

# Run specific test file
pytest tests/test_parser.py
```

### Code Style

We use the following tools to maintain code quality:

- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Run all checks:
```bash
# Format code
black edinet_xbrl_parser tests

# Sort imports
isort edinet_xbrl_parser tests

# Run linting
flake8 edinet_xbrl_parser tests

# Type checking
mypy edinet_xbrl_parser
```

### Commit Messages

Please use clear and descriptive commit messages:

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

Example:
```
Add support for IFRS taxonomy elements

- Add new element mappings for IFRS
- Update parser to handle IFRS contexts
- Add tests for IFRS parsing

Fixes #123
```

## Code of Conduct

Please note that this project follows a Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

## License

By contributing to EDINET XBRL Parser, you agree that your contributions will be licensed under the Apache License 2.0.