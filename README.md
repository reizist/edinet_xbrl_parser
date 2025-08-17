# EDINET XBRL Parser

A Python library for parsing XBRL files from EDINET (Electronic Disclosure for Investors' NETwork).

## Features

- Parse XBRL files from EDINET with ease
- Extract financial statements (Balance Sheet, Income Statement, Cash Flow Statement)
- Calculate financial ratios automatically
- Support for both consolidated and non-consolidated statements
- Type-safe with Python 3.8+ type hints
- Comprehensive test coverage

## Installation

```bash
pip install edinet-xbrl-parser
```

## Quick Start

```python
from edinet_xbrl_parser import XBRLParser

# Parse XBRL file
parser = XBRLParser("path/to/xbrl_file.xbrl")
financial_data = parser.parse()

# Access company information
print(f"Company: {financial_data.company_info.company_name}")
print(f"Fiscal Period: {financial_data.company_info.fiscal_period}")

# Access financial statements
balance_sheet = financial_data.balance_sheet
print(f"Total Assets: {balance_sheet.total_assets:,}")
print(f"Net Assets: {balance_sheet.net_assets:,}")

# Calculate financial ratios
ratios = parser.calculate_ratios(financial_data)
print(f"ROE: {ratios['roe']:.2f}%")
print(f"ROA: {ratios['roa']:.2f}%")
```

## Advanced Usage

### Extracting Specific Context Data

```python
# Get data for specific contexts
parser = XBRLParser("path/to/xbrl_file.xbrl")
xbrl_data = parser.parse_raw()

# Get current year instant data
current_assets = xbrl_data.get_value("jppfs_cor:CurrentAssets", "CurrentYearInstant")

# Get prior year data
prior_assets = xbrl_data.get_value("jppfs_cor:CurrentAssets", "Prior1YearInstant")
```

### Custom Element Extraction

```python
# Define custom elements to extract
custom_elements = {
    "research_expenses": ["jpcrp_cor:ResearchAndDevelopmentExpenses"],
    "employee_count": ["jpcrp_cor:NumberOfEmployees"]
}

parser = XBRLParser("path/to/xbrl_file.xbrl")
custom_data = parser.extract_custom_elements(custom_elements)
```

## Supported Elements

### Balance Sheet
- Current Assets (流動資産)
- Non-current Assets (固定資産)
- Total Assets (資産合計)
- Current Liabilities (流動負債)
- Non-current Liabilities (固定負債)
- Total Liabilities (負債合計)
- Net Assets (純資産合計)

### Income Statement
- Revenue/Net Sales (売上高)
- Operating Income (営業利益)
- Ordinary Income (経常利益)
- Net Income (当期純利益)

### Cash Flow Statement
- Operating Activities (営業活動によるキャッシュフロー)
- Investing Activities (投資活動によるキャッシュフロー)
- Financing Activities (財務活動によるキャッシュフロー)
- Cash and Cash Equivalents (現金及び現金同等物)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/edinet-xbrl-parser.git
cd edinet-xbrl-parser

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
flake8 edinet_xbrl_parser
mypy edinet_xbrl_parser
```

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by [BuffettCode/edinet_xbrl](https://github.com/BuffettCode/edinet_xbrl)
- Built for the Japanese financial analysis community