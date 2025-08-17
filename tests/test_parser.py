"""Tests for XBRL parser."""

import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import Mock, patch, mock_open

from edinet_xbrl_parser import XBRLParser, FinancialStatement
from edinet_xbrl_parser.exceptions import InvalidXBRLFileError


class TestXBRLParser(unittest.TestCase):
    """Test cases for XBRLParser."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_xbrl = """<?xml version="1.0" encoding="UTF-8"?>
<xbrl xmlns="http://www.xbrl.org/2003/instance"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xmlns:xbrli="http://www.xbrl.org/2003/instance"
      xmlns:jppfs_cor="http://disclosure.edinet-fsa.go.jp/taxonomy/jppfs/2024-01-12/jppfs_cor"
      xmlns:jpcrp_cor="http://disclosure.edinet-fsa.go.jp/taxonomy/jpcrp/2024-01-12/jpcrp_cor"
      xmlns:jpdei_cor="http://disclosure.edinet-fsa.go.jp/taxonomy/jpdei/2013-08-31/jpdei_cor">
    
    <xbrli:context id="CurrentYearInstant">
        <xbrli:entity>
            <xbrli:identifier scheme="http://disclosure.edinet-fsa.go.jp">E00000</xbrli:identifier>
        </xbrli:entity>
        <xbrli:period>
            <xbrli:instant>2024-03-31</xbrli:instant>
        </xbrli:period>
    </xbrli:context>
    
    <xbrli:context id="CurrentYearDuration">
        <xbrli:entity>
            <xbrli:identifier scheme="http://disclosure.edinet-fsa.go.jp">E00000</xbrli:identifier>
        </xbrli:entity>
        <xbrli:period>
            <xbrli:startDate>2023-04-01</xbrli:startDate>
            <xbrli:endDate>2024-03-31</xbrli:endDate>
        </xbrli:period>
    </xbrli:context>
    
    <xbrli:unit id="JPY">
        <xbrli:measure>iso4217:JPY</xbrli:measure>
    </xbrli:unit>
    
    <!-- Company Info -->
    <jpdei_cor:FilerNameInJapaneseDEI contextRef="FilingDateInstant">テスト株式会社</jpdei_cor:FilerNameInJapaneseDEI>
    <jpdei_cor:SecurityCodeDEI contextRef="FilingDateInstant">1234</jpdei_cor:SecurityCodeDEI>
    <jpdei_cor:CurrentFiscalYearEndDateDEI contextRef="FilingDateInstant">2024-03-31</jpdei_cor:CurrentFiscalYearEndDateDEI>
    
    <!-- Balance Sheet -->
    <jppfs_cor:CurrentAssets contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">1000000000</jppfs_cor:CurrentAssets>
    <jppfs_cor:NoncurrentAssets contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">2000000000</jppfs_cor:NoncurrentAssets>
    <jppfs_cor:Assets contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">3000000000</jppfs_cor:Assets>
    <jppfs_cor:CurrentLiabilities contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">500000000</jppfs_cor:CurrentLiabilities>
    <jppfs_cor:NoncurrentLiabilities contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">500000000</jppfs_cor:NoncurrentLiabilities>
    <jppfs_cor:Liabilities contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">1000000000</jppfs_cor:Liabilities>
    <jppfs_cor:NetAssets contextRef="CurrentYearInstant" unitRef="JPY" decimals="-6">2000000000</jppfs_cor:NetAssets>
    
    <!-- Income Statement -->
    <jppfs_cor:NetSales contextRef="CurrentYearDuration" unitRef="JPY" decimals="-6">5000000000</jppfs_cor:NetSales>
    <jppfs_cor:OperatingIncome contextRef="CurrentYearDuration" unitRef="JPY" decimals="-6">500000000</jppfs_cor:OperatingIncome>
    <jppfs_cor:OrdinaryIncome contextRef="CurrentYearDuration" unitRef="JPY" decimals="-6">450000000</jppfs_cor:OrdinaryIncome>
    <jppfs_cor:ProfitLoss contextRef="CurrentYearDuration" unitRef="JPY" decimals="-6">300000000</jppfs_cor:ProfitLoss>
    
</xbrl>"""
    
    @patch('pathlib.Path.exists')
    @patch('pathlib.Path.read_bytes')
    def test_parse_xbrl_file(self, mock_read_bytes, mock_exists):
        """Test parsing a simple XBRL file."""
        mock_exists.return_value = True
        mock_read_bytes.return_value = self.sample_xbrl.encode('utf-8')
        
        parser = XBRLParser("test.xbrl")
        result = parser.parse()
        
        # Verify company info
        self.assertEqual(result.company_info.company_name, "テスト株式会社")
        self.assertEqual(result.company_info.securities_code, "1234")
        self.assertEqual(result.company_info.fiscal_period, "2024年03月期")
        
        # Verify balance sheet
        self.assertEqual(result.balance_sheet.current_assets, Decimal("1000000000"))
        self.assertEqual(result.balance_sheet.noncurrent_assets, Decimal("2000000000"))
        self.assertEqual(result.balance_sheet.total_assets, Decimal("3000000000"))
        self.assertEqual(result.balance_sheet.net_assets, Decimal("2000000000"))
        
        # Verify income statement
        self.assertEqual(result.income_statement.revenue, Decimal("5000000000"))
        self.assertEqual(result.income_statement.operating_income, Decimal("500000000"))
        self.assertEqual(result.income_statement.net_income, Decimal("300000000"))
    
    @patch('pathlib.Path.exists')
    @patch('pathlib.Path.read_bytes')
    def test_calculate_ratios(self, mock_read_bytes, mock_exists):
        """Test financial ratio calculation."""
        mock_exists.return_value = True
        mock_read_bytes.return_value = self.sample_xbrl.encode('utf-8')
        
        parser = XBRLParser("test.xbrl")
        financial_data = parser.parse()
        ratios = parser.calculate_ratios(financial_data)
        
        # Verify ratios
        self.assertAlmostEqual(ratios["roe"], 15.0, places=1)  # 300M / 2000M * 100
        self.assertAlmostEqual(ratios["roa"], 10.0, places=1)  # 300M / 3000M * 100
        self.assertAlmostEqual(ratios["operating_margin"], 10.0, places=1)  # 500M / 5000M * 100
        self.assertAlmostEqual(ratios["current_ratio"], 200.0, places=1)  # 1000M / 500M * 100
        self.assertAlmostEqual(ratios["equity_ratio"], 66.67, places=1)  # 2000M / 3000M * 100
    
    @patch('pathlib.Path.exists')
    def test_file_not_found(self, mock_exists):
        """Test handling of non-existent file."""
        mock_exists.return_value = False
        
        parser = XBRLParser("nonexistent.xbrl")
        with self.assertRaises(InvalidXBRLFileError):
            parser.parse()
    
    @patch('pathlib.Path.exists')
    @patch('pathlib.Path.read_bytes')
    def test_invalid_xml(self, mock_read_bytes, mock_exists):
        """Test handling of invalid XML."""
        mock_exists.return_value = True
        mock_read_bytes.return_value = b"<invalid>xml"
        
        parser = XBRLParser("invalid.xbrl")
        # XMLパーサーはrecover=Trueで復旧を試みるため、不正なXMLでも解析される
        # 代わりに、必要なデータが取得できないことを確認
        result = parser.parse()
        self.assertEqual(result.company_info.company_name, "不明")
    
    @patch('pathlib.Path.exists')
    @patch('zipfile.ZipFile')
    def test_parse_zip_file(self, mock_zipfile, mock_exists):
        """Test parsing XBRL from ZIP file."""
        mock_exists.return_value = True
        
        # Mock ZIP file
        mock_zip = Mock()
        mock_zip.__enter__ = Mock(return_value=mock_zip)
        mock_zip.__exit__ = Mock(return_value=None)
        mock_zip.namelist.return_value = [
            "XBRL/PublicDoc/test.xbrl",
            "XBRL/PublicDoc/manifest.xml"
        ]
        
        mock_file = Mock()
        mock_file.__enter__ = Mock(return_value=mock_file)
        mock_file.__exit__ = Mock(return_value=None)
        mock_file.read.return_value = self.sample_xbrl.encode('utf-8')
        
        mock_zip.open.return_value = mock_file
        mock_zipfile.return_value = mock_zip
        
        parser = XBRLParser("test.zip")
        result = parser.parse()
        
        self.assertEqual(result.company_info.company_name, "テスト株式会社")
    
    @patch('pathlib.Path.exists')
    @patch('pathlib.Path.read_bytes')
    def test_parse_raw(self, mock_read_bytes, mock_exists):
        """Test parsing raw XBRL data."""
        mock_exists.return_value = True
        mock_read_bytes.return_value = self.sample_xbrl.encode('utf-8')
        
        parser = XBRLParser("test.xbrl")
        xbrl_data = parser.parse_raw()
        
        # Verify raw data extraction
        self.assertIn("jppfs_cor:Assets", xbrl_data.elements)
        self.assertEqual(
            xbrl_data.get_value("jppfs_cor:Assets", "CurrentYearInstant"),
            "3000000000"
        )
        
        # Verify contexts
        self.assertIn("CurrentYearInstant", xbrl_data.contexts)
        self.assertIn("CurrentYearDuration", xbrl_data.contexts)
        
        # Verify units
        self.assertIn("JPY", xbrl_data.units)
    
    @patch('pathlib.Path.exists')
    @patch('pathlib.Path.read_bytes')
    def test_custom_element_extraction(self, mock_read_bytes, mock_exists):
        """Test custom element extraction."""
        mock_exists.return_value = True
        mock_read_bytes.return_value = self.sample_xbrl.encode('utf-8')
        
        parser = XBRLParser("test.xbrl")
        
        custom_mapping = {
            "total_assets": ["jppfs_cor:Assets"],
            "net_income": ["jppfs_cor:ProfitLoss"],
        }
        
        result = parser.extract_custom_elements(custom_mapping)
        
        self.assertEqual(result["total_assets"], "3000000000")
        self.assertEqual(result["net_income"], "300000000")


class TestFinancialStatement(unittest.TestCase):
    """Test cases for FinancialStatement model."""
    
    def test_to_dict_conversion(self):
        """Test conversion to dictionary."""
        from edinet_xbrl_parser.models import CompanyInfo, BalanceSheet, IncomeStatement, CashFlowStatement
        
        statement = FinancialStatement(
            company_info=CompanyInfo(
                company_name="テスト株式会社",
                fiscal_period="2024年03月期"
            ),
            balance_sheet=BalanceSheet(
                total_assets=Decimal("1000000000"),
                net_assets=Decimal("500000000")
            ),
            income_statement=IncomeStatement(
                revenue=Decimal("2000000000"),
                net_income=Decimal("100000000")
            ),
            cash_flow_statement=CashFlowStatement()
        )
        
        result = statement.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result["company_info"]["company_name"], "テスト株式会社")
        self.assertEqual(result["balance_sheet"]["total_assets"], "1000000000")
        self.assertEqual(result["income_statement"]["revenue"], "2000000000")


if __name__ == "__main__":
    unittest.main()