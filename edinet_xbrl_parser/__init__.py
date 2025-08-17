"""EDINET XBRL Parser - A Python library for parsing XBRL files from EDINET."""

from .parser import XBRLParser
from .models import (
    CompanyInfo,
    BalanceSheet,
    IncomeStatement,
    CashFlowStatement,
    FinancialStatement,
    XBRLData,
)
from .exceptions import XBRLParseError, ElementNotFoundError

__version__ = "0.1.0"
__all__ = [
    "XBRLParser",
    "CompanyInfo",
    "BalanceSheet",
    "IncomeStatement",
    "CashFlowStatement",
    "FinancialStatement",
    "XBRLData",
    "XBRLParseError",
    "ElementNotFoundError",
]