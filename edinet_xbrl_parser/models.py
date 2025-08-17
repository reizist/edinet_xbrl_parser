"""Data models for EDINET XBRL parser."""

from datetime import date
from decimal import Decimal
import decimal
from typing import Optional, Dict, List, Any
from pydantic import BaseModel, Field, ConfigDict


class CompanyInfo(BaseModel):
    """Company information extracted from XBRL."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    company_name: str = Field(..., description="Company name in Japanese")
    securities_code: Optional[str] = Field(None, description="Securities code")
    edinet_code: Optional[str] = Field(None, description="EDINET code")
    fiscal_period: str = Field(..., description="Fiscal period (e.g., 2024年3月期)")
    accounting_standard: Optional[str] = Field(None, description="Accounting standard (JGAAP/IFRS)")
    fiscal_year_end: Optional[date] = Field(None, description="Fiscal year end date")


class BalanceSheet(BaseModel):
    """Balance sheet data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    # Assets
    current_assets: Optional[Decimal] = Field(None, description="Current assets")
    cash_and_deposits: Optional[Decimal] = Field(None, description="Cash and deposits")
    notes_and_accounts_receivable: Optional[Decimal] = Field(None, description="Notes and accounts receivable")
    inventories: Optional[Decimal] = Field(None, description="Inventories")
    
    noncurrent_assets: Optional[Decimal] = Field(None, description="Non-current assets")
    property_plant_equipment: Optional[Decimal] = Field(None, description="Property, plant and equipment")
    intangible_assets: Optional[Decimal] = Field(None, description="Intangible assets")
    investments_and_other_assets: Optional[Decimal] = Field(None, description="Investments and other assets")
    
    total_assets: Optional[Decimal] = Field(None, description="Total assets")
    
    # Liabilities
    current_liabilities: Optional[Decimal] = Field(None, description="Current liabilities")
    notes_and_accounts_payable: Optional[Decimal] = Field(None, description="Notes and accounts payable")
    short_term_loans_payable: Optional[Decimal] = Field(None, description="Short-term loans payable")
    
    noncurrent_liabilities: Optional[Decimal] = Field(None, description="Non-current liabilities")
    bonds_payable: Optional[Decimal] = Field(None, description="Bonds payable")
    long_term_loans_payable: Optional[Decimal] = Field(None, description="Long-term loans payable")
    
    total_liabilities: Optional[Decimal] = Field(None, description="Total liabilities")
    
    # Equity
    shareholders_equity: Optional[Decimal] = Field(None, description="Shareholders' equity")
    capital_stock: Optional[Decimal] = Field(None, description="Capital stock")
    capital_surplus: Optional[Decimal] = Field(None, description="Capital surplus")
    retained_earnings: Optional[Decimal] = Field(None, description="Retained earnings")
    treasury_stock: Optional[Decimal] = Field(None, description="Treasury stock")
    
    net_assets: Optional[Decimal] = Field(None, description="Net assets")


class IncomeStatement(BaseModel):
    """Income statement data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    revenue: Optional[Decimal] = Field(None, description="Revenue/Net sales")
    cost_of_sales: Optional[Decimal] = Field(None, description="Cost of sales")
    gross_profit: Optional[Decimal] = Field(None, description="Gross profit")
    
    selling_general_administrative_expenses: Optional[Decimal] = Field(None, description="SG&A expenses")
    operating_income: Optional[Decimal] = Field(None, description="Operating income")
    
    non_operating_income: Optional[Decimal] = Field(None, description="Non-operating income")
    non_operating_expenses: Optional[Decimal] = Field(None, description="Non-operating expenses")
    ordinary_income: Optional[Decimal] = Field(None, description="Ordinary income")
    
    extraordinary_income: Optional[Decimal] = Field(None, description="Extraordinary income")
    extraordinary_losses: Optional[Decimal] = Field(None, description="Extraordinary losses")
    income_before_income_taxes: Optional[Decimal] = Field(None, description="Income before income taxes")
    
    income_taxes: Optional[Decimal] = Field(None, description="Income taxes")
    net_income: Optional[Decimal] = Field(None, description="Net income")
    
    # Per share data
    earnings_per_share: Optional[Decimal] = Field(None, description="Earnings per share")
    diluted_earnings_per_share: Optional[Decimal] = Field(None, description="Diluted earnings per share")


class CashFlowStatement(BaseModel):
    """Cash flow statement data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    operating_activities: Optional[Decimal] = Field(None, description="Cash flows from operating activities")
    investing_activities: Optional[Decimal] = Field(None, description="Cash flows from investing activities")
    financing_activities: Optional[Decimal] = Field(None, description="Cash flows from financing activities")
    
    effect_of_exchange_rate_changes: Optional[Decimal] = Field(None, description="Effect of exchange rate changes")
    net_increase_in_cash: Optional[Decimal] = Field(None, description="Net increase (decrease) in cash")
    
    cash_at_beginning: Optional[Decimal] = Field(None, description="Cash and cash equivalents at beginning of period")
    cash_at_end: Optional[Decimal] = Field(None, description="Cash and cash equivalents at end of period")


class FinancialStatement(BaseModel):
    """Complete financial statement data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    company_info: CompanyInfo
    balance_sheet: BalanceSheet
    income_statement: IncomeStatement
    cash_flow_statement: CashFlowStatement
    
    # Metadata
    is_consolidated: bool = Field(True, description="Whether this is consolidated financial data")
    reporting_date: Optional[date] = Field(None, description="Reporting date")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary with proper decimal serialization."""
        return self.model_dump(mode="json")


class XBRLElement(BaseModel):
    """Individual XBRL element data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    name: str = Field(..., description="Element name")
    value: Any = Field(..., description="Element value")
    context_ref: str = Field(..., description="Context reference")
    unit_ref: Optional[str] = Field(None, description="Unit reference")
    decimals: Optional[int] = Field(None, description="Decimal places")
    
    def get_numeric_value(self) -> Optional[Decimal]:
        """Get numeric value as Decimal."""
        if self.value is None:
            return None
        try:
            return Decimal(str(self.value))
        except (ValueError, TypeError, decimal.InvalidOperation):
            return None


class XBRLData(BaseModel):
    """Container for raw XBRL data."""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    elements: Dict[str, List[XBRLElement]] = Field(default_factory=dict)
    contexts: Dict[str, Dict[str, Any]] = Field(default_factory=dict)
    units: Dict[str, str] = Field(default_factory=dict)
    
    def add_element(self, element: XBRLElement) -> None:
        """Add an element to the data container."""
        if element.name not in self.elements:
            self.elements[element.name] = []
        self.elements[element.name].append(element)
    
    def get_element(self, name: str, context_ref: Optional[str] = None) -> Optional[XBRLElement]:
        """Get an element by name and optional context."""
        elements = self.elements.get(name, [])
        
        if not elements:
            return None
        
        if context_ref:
            for element in elements:
                if element.context_ref == context_ref:
                    return element
        
        return elements[0] if elements else None
    
    def get_value(
        self, 
        name: str, 
        context_ref: Optional[str] = None,
        default: Any = None
    ) -> Any:
        """Get element value with optional default."""
        element = self.get_element(name, context_ref)
        return element.value if element else default
    
    def get_numeric_value(
        self,
        name: str,
        context_ref: Optional[str] = None,
        default: Optional[Decimal] = None
    ) -> Optional[Decimal]:
        """Get numeric value as Decimal."""
        element = self.get_element(name, context_ref)
        if element:
            return element.get_numeric_value()
        return default