"""Main XBRL parser implementation."""

import re
import zipfile
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Dict, List, Optional, Union, Any
from lxml import etree

from .models import (
    CompanyInfo,
    BalanceSheet,
    IncomeStatement,
    CashFlowStatement,
    FinancialStatement,
    XBRLElement,
    XBRLData,
)
from .element_mappings import (
    CONTEXT_MAPPINGS,
    COMPANY_INFO_ELEMENTS,
    BALANCE_SHEET_ELEMENTS,
    INCOME_STATEMENT_ELEMENTS,
    CASH_FLOW_ELEMENTS,
)
from .exceptions import XBRLParseError, InvalidXBRLFileError


class XBRLParser:
    """Parser for EDINET XBRL files."""
    
    def __init__(self, file_path: Union[str, Path]):
        """
        Initialize parser with XBRL file path.
        
        Args:
            file_path: Path to XBRL file or ZIP file containing XBRL
        """
        self.file_path = Path(file_path)
        self._xml_content: Optional[bytes] = None
        self._root: Optional[etree._Element] = None
        self._namespaces: Dict[str, str] = {}
        self._xbrl_data: Optional[XBRLData] = None
    
    def parse(self) -> FinancialStatement:
        """
        Parse XBRL file and extract financial statement data.
        
        Returns:
            FinancialStatement object containing parsed data
            
        Raises:
            XBRLParseError: If parsing fails
        """
        # Load and parse the XBRL file
        self._load_file()
        self._parse_xml()
        self._extract_data()
        
        # Extract financial statements
        company_info = self._extract_company_info()
        balance_sheet = self._extract_balance_sheet()
        income_statement = self._extract_income_statement()
        cash_flow = self._extract_cash_flow()
        
        # Determine if consolidated
        is_consolidated = self._is_consolidated_statement()
        
        return FinancialStatement(
            company_info=company_info,
            balance_sheet=balance_sheet,
            income_statement=income_statement,
            cash_flow_statement=cash_flow,
            is_consolidated=is_consolidated,
        )
    
    def parse_raw(self) -> XBRLData:
        """
        Parse XBRL file and return raw data.
        
        Returns:
            XBRLData object containing all parsed elements
        """
        if not self._xbrl_data:
            self._load_file()
            self._parse_xml()
            self._extract_data()
        
        return self._xbrl_data
    
    def calculate_ratios(self, financial_data: FinancialStatement) -> Dict[str, float]:
        """
        Calculate financial ratios from financial statement.
        
        Args:
            financial_data: FinancialStatement object
            
        Returns:
            Dictionary of calculated ratios
        """
        ratios = {}
        bs = financial_data.balance_sheet
        income = financial_data.income_statement
        
        # Profitability ratios
        if bs.net_assets and bs.net_assets > 0 and income.net_income:
            ratios["roe"] = float(income.net_income / bs.net_assets * 100)
        
        if bs.total_assets and bs.total_assets > 0 and income.net_income:
            ratios["roa"] = float(income.net_income / bs.total_assets * 100)
        
        if income.revenue and income.revenue > 0:
            if income.operating_income:
                ratios["operating_margin"] = float(income.operating_income / income.revenue * 100)
            if income.net_income:
                ratios["net_margin"] = float(income.net_income / income.revenue * 100)
        
        # Stability ratios
        if bs.current_liabilities and bs.current_liabilities > 0 and bs.current_assets:
            ratios["current_ratio"] = float(bs.current_assets / bs.current_liabilities * 100)
        
        if bs.total_assets and bs.total_assets > 0 and bs.net_assets:
            ratios["equity_ratio"] = float(bs.net_assets / bs.total_assets * 100)
        
        if bs.net_assets and bs.net_assets > 0 and bs.total_liabilities:
            ratios["debt_equity_ratio"] = float(bs.total_liabilities / bs.net_assets * 100)
        
        return ratios
    
    def extract_custom_elements(self, element_mapping: Dict[str, List[str]]) -> Dict[str, Any]:
        """
        Extract custom elements based on provided mapping.
        
        Args:
            element_mapping: Dictionary mapping custom names to element names
            
        Returns:
            Dictionary of extracted values
        """
        if not self._xbrl_data:
            self.parse_raw()
        
        results = {}
        for key, element_names in element_mapping.items():
            value = self._find_element_value(element_names)
            if value is not None:
                results[key] = value
        
        return results
    
    def _load_file(self) -> None:
        """Load XBRL content from file."""
        if not self.file_path.exists():
            raise InvalidXBRLFileError(f"File not found: {self.file_path}")
        
        if self.file_path.suffix.lower() == ".zip":
            # Handle ZIP file
            self._xml_content = self._extract_from_zip()
        else:
            # Handle direct XBRL file
            self._xml_content = self.file_path.read_bytes()
    
    def _extract_from_zip(self) -> bytes:
        """Extract XBRL content from ZIP file."""
        with zipfile.ZipFile(self.file_path, 'r') as zf:
            # Find XBRL file in ZIP
            xbrl_files = [
                name for name in zf.namelist()
                if name.endswith('.xbrl') and 'PublicDoc' in name
            ]
            
            if not xbrl_files:
                raise InvalidXBRLFileError("No XBRL file found in ZIP")
            
            # Use the first XBRL file found
            with zf.open(xbrl_files[0]) as f:
                return f.read()
    
    def _parse_xml(self) -> None:
        """Parse XML content."""
        try:
            parser = etree.XMLParser(recover=True, encoding='utf-8')
            self._root = etree.fromstring(self._xml_content, parser=parser)
            self._extract_namespaces()
        except etree.XMLSyntaxError as e:
            raise InvalidXBRLFileError(f"Failed to parse XML: {e}")
    
    def _extract_namespaces(self) -> None:
        """Extract namespaces from root element."""
        self._namespaces = dict(self._root.nsmap) if self._root.nsmap else {}
        
        # Ensure common prefixes are available
        if None in self._namespaces:
            self._namespaces['xbrli'] = self._namespaces[None]
            del self._namespaces[None]
        
        # Add default namespaces if not present
        if 'xbrli' not in self._namespaces:
            self._namespaces['xbrli'] = 'http://www.xbrl.org/2003/instance'
    
    def _extract_data(self) -> None:
        """Extract all data from XBRL."""
        self._xbrl_data = XBRLData()
        
        # Extract contexts
        for context in self._root.findall('.//xbrli:context', self._namespaces):
            context_id = context.get('id')
            if context_id:
                self._xbrl_data.contexts[context_id] = self._parse_context(context)
        
        # Extract units
        for unit in self._root.findall('.//xbrli:unit', self._namespaces):
            unit_id = unit.get('id')
            if unit_id:
                measure = unit.find('.//xbrli:measure', self._namespaces)
                if measure is not None and measure.text:
                    self._xbrl_data.units[unit_id] = measure.text
        
        # Extract all elements
        for elem in self._root.iter():
            if hasattr(elem, 'tag') and isinstance(elem.tag, str) and '}' in elem.tag:
                namespace, local_name = elem.tag.split('}')
                namespace = namespace[1:]  # Remove leading '{'
                
                # Find prefix for namespace
                prefix = None
                for p, ns in self._namespaces.items():
                    if ns == namespace:
                        prefix = p
                        break
                
                if prefix and elem.text and elem.text.strip():
                    element_name = f"{prefix}:{local_name}"
                    xbrl_element = XBRLElement(
                        name=element_name,
                        value=elem.text.strip(),
                        context_ref=elem.get('contextRef', ''),
                        unit_ref=elem.get('unitRef'),
                        decimals=elem.get('decimals'),
                    )
                    self._xbrl_data.add_element(xbrl_element)
    
    def _parse_context(self, context_elem: etree._Element) -> Dict[str, Any]:
        """Parse context element."""
        context_data = {}
        
        # Extract period
        period = context_elem.find('.//xbrli:period', self._namespaces)
        if period is not None:
            instant = period.find('xbrli:instant', self._namespaces)
            if instant is not None and instant.text:
                context_data['instant'] = instant.text
            else:
                start_date = period.find('xbrli:startDate', self._namespaces)
                end_date = period.find('xbrli:endDate', self._namespaces)
                if start_date is not None and start_date.text:
                    context_data['startDate'] = start_date.text
                if end_date is not None and end_date.text:
                    context_data['endDate'] = end_date.text
        
        # Extract entity
        entity = context_elem.find('.//xbrli:entity', self._namespaces)
        if entity is not None:
            identifier = entity.find('xbrli:identifier', self._namespaces)
            if identifier is not None and identifier.text:
                context_data['identifier'] = identifier.text
        
        return context_data
    
    def _extract_company_info(self) -> CompanyInfo:
        """Extract company information."""
        company_name = self._find_element_value(COMPANY_INFO_ELEMENTS["company_name"])
        securities_code = self._find_element_value(COMPANY_INFO_ELEMENTS["securities_code"])
        edinet_code = self._find_element_value(COMPANY_INFO_ELEMENTS["edinet_code"])
        fiscal_year_end_str = self._find_element_value(COMPANY_INFO_ELEMENTS["fiscal_year_end"])
        
        # Parse fiscal period
        fiscal_period = "不明"
        fiscal_year_end = None
        if fiscal_year_end_str:
            try:
                fiscal_year_end = datetime.strptime(fiscal_year_end_str, "%Y-%m-%d").date()
                fiscal_period = fiscal_year_end.strftime("%Y年%m月期")
            except ValueError:
                fiscal_period = self._infer_fiscal_period()
        
        return CompanyInfo(
            company_name=company_name or "不明",
            securities_code=securities_code,
            edinet_code=edinet_code,
            fiscal_period=fiscal_period,
            fiscal_year_end=fiscal_year_end,
        )
    
    def _extract_balance_sheet(self) -> BalanceSheet:
        """Extract balance sheet data."""
        data = {}
        
        for field, element_names in BALANCE_SHEET_ELEMENTS.items():
            value = self._find_numeric_value(element_names)
            if value is not None:
                data[field] = value
        
        return BalanceSheet(**data)
    
    def _extract_income_statement(self) -> IncomeStatement:
        """Extract income statement data."""
        data = {}
        
        for field, element_names in INCOME_STATEMENT_ELEMENTS.items():
            value = self._find_numeric_value(element_names)
            if value is not None:
                data[field] = value
        
        return IncomeStatement(**data)
    
    def _extract_cash_flow(self) -> CashFlowStatement:
        """Extract cash flow statement data."""
        data = {}
        
        for field, element_names in CASH_FLOW_ELEMENTS.items():
            if field == "cash_at_beginning":
                # Use prior year instant context
                value = self._find_numeric_value(
                    element_names, 
                    context_patterns=CONTEXT_MAPPINGS["prior_year_instant"]
                )
            elif field == "cash_at_end":
                # Use current year instant context
                value = self._find_numeric_value(
                    element_names,
                    context_patterns=CONTEXT_MAPPINGS["current_year_instant"]
                )
            else:
                # Use current year duration context
                value = self._find_numeric_value(
                    element_names,
                    context_patterns=CONTEXT_MAPPINGS["current_year_duration"]
                )
            
            if value is not None:
                data[field] = value
        
        return CashFlowStatement(**data)
    
    def _find_element_value(
        self, 
        element_names: List[str],
        context_patterns: Optional[List[str]] = None
    ) -> Optional[str]:
        """Find element value by trying multiple element names."""
        if not self._xbrl_data:
            return None
        
        for element_name in element_names:
            if context_patterns:
                # Try specific contexts
                for context_pattern in context_patterns:
                    value = self._xbrl_data.get_value(element_name, context_pattern)
                    if value:
                        return value
            else:
                # Try current year contexts first
                for context_list in [
                    CONTEXT_MAPPINGS["current_year_instant"],
                    CONTEXT_MAPPINGS["current_year_duration"],
                ]:
                    for context in context_list:
                        value = self._xbrl_data.get_value(element_name, context)
                        if value:
                            return value
                
                # Try without specific context
                value = self._xbrl_data.get_value(element_name)
                if value:
                    return value
        
        return None
    
    def _find_numeric_value(
        self,
        element_names: List[str],
        context_patterns: Optional[List[str]] = None
    ) -> Optional[Decimal]:
        """Find numeric value by trying multiple element names."""
        value_str = self._find_element_value(element_names, context_patterns)
        if value_str:
            try:
                # Remove commas and convert to Decimal
                clean_value = value_str.replace(',', '')
                return Decimal(clean_value)
            except (ValueError, TypeError):
                pass
        
        return None
    
    def _is_consolidated_statement(self) -> bool:
        """Determine if the statement is consolidated."""
        # Check for non-consolidated member context
        for context_id in self._xbrl_data.contexts:
            if "NonConsolidatedMember" in context_id:
                # Check if we have data with this context
                for elements in self._xbrl_data.elements.values():
                    for element in elements:
                        if element.context_ref == context_id:
                            return False
        
        return True
    
    def _infer_fiscal_period(self) -> str:
        """Infer fiscal period from available data."""
        # Try to find period from contexts
        for context_id, context_data in self._xbrl_data.contexts.items():
            if "CurrentYearInstant" in context_id and "instant" in context_data:
                try:
                    date_obj = datetime.strptime(context_data["instant"], "%Y-%m-%d")
                    return date_obj.strftime("%Y年%m月期")
                except ValueError:
                    pass
        
        return "不明"