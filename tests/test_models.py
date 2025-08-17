"""Tests for data models."""

import unittest
from decimal import Decimal
from datetime import date

from edinet_xbrl_parser.models import (
    CompanyInfo,
    BalanceSheet,
    IncomeStatement,
    CashFlowStatement,
    FinancialStatement,
    XBRLElement,
    XBRLData,
)


class TestCompanyInfo(unittest.TestCase):
    """Test cases for CompanyInfo model."""
    
    def test_company_info_creation(self):
        """Test creating a CompanyInfo instance."""
        info = CompanyInfo(
            company_name="テスト株式会社",
            securities_code="1234",
            edinet_code="E00000",
            fiscal_period="2024年03月期",
            accounting_standard="JGAAP",
            fiscal_year_end=date(2024, 3, 31)
        )
        
        self.assertEqual(info.company_name, "テスト株式会社")
        self.assertEqual(info.securities_code, "1234")
        self.assertEqual(info.edinet_code, "E00000")
        self.assertEqual(info.fiscal_period, "2024年03月期")
        self.assertEqual(info.accounting_standard, "JGAAP")
        self.assertEqual(info.fiscal_year_end, date(2024, 3, 31))
    
    def test_optional_fields(self):
        """Test CompanyInfo with optional fields."""
        info = CompanyInfo(
            company_name="テスト株式会社",
            fiscal_period="2024年03月期"
        )
        
        self.assertIsNone(info.securities_code)
        self.assertIsNone(info.edinet_code)
        self.assertIsNone(info.accounting_standard)
        self.assertIsNone(info.fiscal_year_end)


class TestBalanceSheet(unittest.TestCase):
    """Test cases for BalanceSheet model."""
    
    def test_balance_sheet_creation(self):
        """Test creating a BalanceSheet instance."""
        bs = BalanceSheet(
            current_assets=Decimal("1000000000"),
            noncurrent_assets=Decimal("2000000000"),
            total_assets=Decimal("3000000000"),
            current_liabilities=Decimal("500000000"),
            noncurrent_liabilities=Decimal("500000000"),
            total_liabilities=Decimal("1000000000"),
            net_assets=Decimal("2000000000")
        )
        
        self.assertEqual(bs.current_assets, Decimal("1000000000"))
        self.assertEqual(bs.total_assets, Decimal("3000000000"))
        self.assertEqual(bs.net_assets, Decimal("2000000000"))
    
    def test_partial_data(self):
        """Test BalanceSheet with partial data."""
        bs = BalanceSheet(
            total_assets=Decimal("1000000000"),
            net_assets=Decimal("500000000")
        )
        
        self.assertIsNone(bs.current_assets)
        self.assertIsNone(bs.noncurrent_assets)
        self.assertEqual(bs.total_assets, Decimal("1000000000"))
        self.assertEqual(bs.net_assets, Decimal("500000000"))


class TestIncomeStatement(unittest.TestCase):
    """Test cases for IncomeStatement model."""
    
    def test_income_statement_creation(self):
        """Test creating an IncomeStatement instance."""
        income = IncomeStatement(
            revenue=Decimal("5000000000"),
            cost_of_sales=Decimal("3000000000"),
            gross_profit=Decimal("2000000000"),
            operating_income=Decimal("500000000"),
            ordinary_income=Decimal("450000000"),
            net_income=Decimal("300000000"),
            earnings_per_share=Decimal("50.25")
        )
        
        self.assertEqual(income.revenue, Decimal("5000000000"))
        self.assertEqual(income.operating_income, Decimal("500000000"))
        self.assertEqual(income.net_income, Decimal("300000000"))
        self.assertEqual(income.earnings_per_share, Decimal("50.25"))


class TestXBRLElement(unittest.TestCase):
    """Test cases for XBRLElement model."""
    
    def test_xbrl_element_creation(self):
        """Test creating an XBRLElement instance."""
        element = XBRLElement(
            name="jppfs_cor:Assets",
            value="1000000000",
            context_ref="CurrentYearInstant",
            unit_ref="JPY",
            decimals=-6
        )
        
        self.assertEqual(element.name, "jppfs_cor:Assets")
        self.assertEqual(element.value, "1000000000")
        self.assertEqual(element.context_ref, "CurrentYearInstant")
        self.assertEqual(element.unit_ref, "JPY")
        self.assertEqual(element.decimals, -6)
    
    def test_get_numeric_value(self):
        """Test getting numeric value from element."""
        element = XBRLElement(
            name="test",
            value="1234567.89",
            context_ref="test"
        )
        
        numeric_value = element.get_numeric_value()
        self.assertEqual(numeric_value, Decimal("1234567.89"))
    
    def test_get_numeric_value_invalid(self):
        """Test getting numeric value from non-numeric element."""
        element = XBRLElement(
            name="test",
            value="Not a number",
            context_ref="test"
        )
        
        numeric_value = element.get_numeric_value()
        self.assertIsNone(numeric_value)


class TestXBRLData(unittest.TestCase):
    """Test cases for XBRLData model."""
    
    def test_add_element(self):
        """Test adding elements to XBRLData."""
        data = XBRLData()
        
        element1 = XBRLElement(
            name="jppfs_cor:Assets",
            value="1000000000",
            context_ref="CurrentYearInstant"
        )
        
        element2 = XBRLElement(
            name="jppfs_cor:Assets",
            value="900000000",
            context_ref="Prior1YearInstant"
        )
        
        data.add_element(element1)
        data.add_element(element2)
        
        self.assertIn("jppfs_cor:Assets", data.elements)
        self.assertEqual(len(data.elements["jppfs_cor:Assets"]), 2)
    
    def test_get_element(self):
        """Test getting element from XBRLData."""
        data = XBRLData()
        
        element = XBRLElement(
            name="jppfs_cor:Assets",
            value="1000000000",
            context_ref="CurrentYearInstant"
        )
        
        data.add_element(element)
        
        # Get with context
        retrieved = data.get_element("jppfs_cor:Assets", "CurrentYearInstant")
        self.assertEqual(retrieved.value, "1000000000")
        
        # Get without context
        retrieved = data.get_element("jppfs_cor:Assets")
        self.assertEqual(retrieved.value, "1000000000")
        
        # Get non-existent element
        retrieved = data.get_element("non:existent")
        self.assertIsNone(retrieved)
    
    def test_get_value(self):
        """Test getting value from XBRLData."""
        data = XBRLData()
        
        element = XBRLElement(
            name="jppfs_cor:Assets",
            value="1000000000",
            context_ref="CurrentYearInstant"
        )
        
        data.add_element(element)
        
        # Get existing value
        value = data.get_value("jppfs_cor:Assets", "CurrentYearInstant")
        self.assertEqual(value, "1000000000")
        
        # Get with default
        value = data.get_value("non:existent", default="0")
        self.assertEqual(value, "0")
    
    def test_get_numeric_value(self):
        """Test getting numeric value from XBRLData."""
        data = XBRLData()
        
        element = XBRLElement(
            name="jppfs_cor:Assets",
            value="1000000000",
            context_ref="CurrentYearInstant"
        )
        
        data.add_element(element)
        
        # Get numeric value
        value = data.get_numeric_value("jppfs_cor:Assets", "CurrentYearInstant")
        self.assertEqual(value, Decimal("1000000000"))
        
        # Get with default
        value = data.get_numeric_value("non:existent", default=Decimal("0"))
        self.assertEqual(value, Decimal("0"))


if __name__ == "__main__":
    unittest.main()