"""Element name mappings for EDINET XBRL taxonomy."""

from typing import Dict, List

# Context mappings
CONTEXT_MAPPINGS = {
    "current_year_instant": [
        "CurrentYearInstant",
        "CurrentYearInstant_NonConsolidatedMember",
    ],
    "current_year_duration": [
        "CurrentYearDuration",
        "CurrentYearDuration_NonConsolidatedMember",
    ],
    "prior_year_instant": [
        "Prior1YearInstant",
        "Prior1YearInstant_NonConsolidatedMember",
    ],
    "prior_year_duration": [
        "Prior1YearDuration",
        "Prior1YearDuration_NonConsolidatedMember",
    ],
}

# Company information element mappings
COMPANY_INFO_ELEMENTS: Dict[str, List[str]] = {
    "company_name": [
        "jpdei_cor:FilerNameInJapaneseDEI",
        "jpdei_cor:CompanyNameInJapaneseDEI",
        "jpcrp_cor:CompanyNameCoverPage",
    ],
    "securities_code": [
        "jpdei_cor:SecurityCodeDEI",
        "jpcrp_cor:SecuritiesCodeCoverPage",
    ],
    "edinet_code": [
        "jpdei_cor:EDINETCodeDEI",
    ],
    "accounting_standard": [
        "jpdei_cor:AccountingStandardsDEI",
    ],
    "fiscal_year_end": [
        "jpdei_cor:CurrentFiscalYearEndDateDEI",
        "jpdei_cor:CurrentPeriodEndDateDEI",
    ],
}

# Balance sheet element mappings
BALANCE_SHEET_ELEMENTS: Dict[str, List[str]] = {
    # Assets
    "current_assets": [
        "jppfs_cor:CurrentAssets",
        "jppfs_cor:CurrentAssetsIFRS",
    ],
    "cash_and_deposits": [
        "jppfs_cor:CashAndDeposits",
        "jppfs_cor:CashAndCashEquivalentsIFRS",
    ],
    "notes_and_accounts_receivable": [
        "jppfs_cor:NotesAndAccountsReceivableTrade",
        "jppfs_cor:TradeAndOtherReceivablesIFRS",
    ],
    "inventories": [
        "jppfs_cor:Inventories",
        "jppfs_cor:InventoriesIFRS",
    ],
    "noncurrent_assets": [
        "jppfs_cor:NoncurrentAssets",
        "jppfs_cor:NonCurrentAssetsIFRS",
    ],
    "property_plant_equipment": [
        "jppfs_cor:PropertyPlantAndEquipment",
        "jppfs_cor:PropertyPlantAndEquipmentIFRS",
    ],
    "intangible_assets": [
        "jppfs_cor:IntangibleAssets",
        "jppfs_cor:IntangibleAssetsAndGoodwillIFRS",
    ],
    "investments_and_other_assets": [
        "jppfs_cor:InvestmentsAndOtherAssets",
        "jppfs_cor:OtherFinancialAssetsNonCurrentIFRS",
    ],
    "total_assets": [
        "jppfs_cor:Assets",
        "jppfs_cor:AssetsIFRS",
    ],
    
    # Liabilities
    "current_liabilities": [
        "jppfs_cor:CurrentLiabilities",
        "jppfs_cor:CurrentLiabilitiesIFRS",
    ],
    "notes_and_accounts_payable": [
        "jppfs_cor:NotesAndAccountsPayableTrade",
        "jppfs_cor:TradeAndOtherPayablesIFRS",
    ],
    "short_term_loans_payable": [
        "jppfs_cor:ShortTermLoansPayable",
        "jppfs_cor:ShortTermBorrowingsIFRS",
    ],
    "noncurrent_liabilities": [
        "jppfs_cor:NoncurrentLiabilities",
        "jppfs_cor:NonCurrentLiabilitiesIFRS",
    ],
    "bonds_payable": [
        "jppfs_cor:BondsPayable",
        "jppfs_cor:BondsAndBorrowingsNonCurrentIFRS",
    ],
    "long_term_loans_payable": [
        "jppfs_cor:LongTermLoansPayable",
        "jppfs_cor:LongTermBorrowingsIFRS",
    ],
    "total_liabilities": [
        "jppfs_cor:Liabilities",
        "jppfs_cor:LiabilitiesIFRS",
    ],
    
    # Equity
    "shareholders_equity": [
        "jppfs_cor:ShareholdersEquity",
        "jppfs_cor:EquityAttributableToOwnersOfParentIFRS",
    ],
    "capital_stock": [
        "jppfs_cor:CapitalStock",
        "jppfs_cor:IssuedCapitalIFRS",
    ],
    "capital_surplus": [
        "jppfs_cor:CapitalSurplus",
        "jppfs_cor:CapitalReservesIFRS",
    ],
    "retained_earnings": [
        "jppfs_cor:RetainedEarnings",
        "jppfs_cor:RetainedEarningsIFRS",
    ],
    "treasury_stock": [
        "jppfs_cor:TreasuryStock",
        "jppfs_cor:TreasurySharesIFRS",
    ],
    "net_assets": [
        "jppfs_cor:NetAssets",
        "jppfs_cor:EquityIFRS",
    ],
}

# Income statement element mappings
INCOME_STATEMENT_ELEMENTS: Dict[str, List[str]] = {
    "revenue": [
        "jppfs_cor:NetSales",
        "jppfs_cor:OperatingRevenue",
        "jppfs_cor:RevenueIFRS",
        "jppfs_cor:Sales",
    ],
    "cost_of_sales": [
        "jppfs_cor:CostOfSales",
        "jppfs_cor:CostOfSalesIFRS",
    ],
    "gross_profit": [
        "jppfs_cor:GrossProfit",
        "jppfs_cor:GrossProfitIFRS",
    ],
    "selling_general_administrative_expenses": [
        "jppfs_cor:SellingGeneralAndAdministrativeExpenses",
        "jppfs_cor:SellingGeneralAndAdministrativeExpensesIFRS",
    ],
    "operating_income": [
        "jppfs_cor:OperatingIncome",
        "jppfs_cor:OperatingProfitLossIFRS",
    ],
    "non_operating_income": [
        "jppfs_cor:NonOperatingIncome",
        "jppfs_cor:FinanceIncomeIFRS",
    ],
    "non_operating_expenses": [
        "jppfs_cor:NonOperatingExpenses",
        "jppfs_cor:FinanceCostsIFRS",
    ],
    "ordinary_income": [
        "jppfs_cor:OrdinaryIncome",
        "jppfs_cor:ProfitLossBeforeTaxIFRS",
    ],
    "extraordinary_income": [
        "jppfs_cor:ExtraordinaryIncome",
    ],
    "extraordinary_losses": [
        "jppfs_cor:ExtraordinaryLoss",
    ],
    "income_before_income_taxes": [
        "jppfs_cor:IncomeBeforeIncomeTaxes",
        "jppfs_cor:ProfitLossBeforeTaxIFRS",
    ],
    "income_taxes": [
        "jppfs_cor:IncomeTaxes",
        "jppfs_cor:IncomeTaxExpenseIFRS",
    ],
    "net_income": [
        "jppfs_cor:ProfitLoss",
        "jppfs_cor:NetIncome",
        "jppfs_cor:ProfitLossIFRS",
        "jppfs_cor:ProfitLossAttributableToOwnersOfParentIFRS",
    ],
    "earnings_per_share": [
        "jppfs_cor:BasicEarningsPerShare",
        "jppfs_cor:BasicEarningsLossPerShareIFRS",
    ],
    "diluted_earnings_per_share": [
        "jppfs_cor:DilutedEarningsPerShare",
        "jppfs_cor:DilutedEarningsLossPerShareIFRS",
    ],
}

# Cash flow statement element mappings
CASH_FLOW_ELEMENTS: Dict[str, List[str]] = {
    "operating_activities": [
        "jppfs_cor:NetCashProvidedByUsedInOperatingActivities",
        "jppfs_cor:CashFlowsFromUsedInOperatingActivitiesIFRS",
    ],
    "investing_activities": [
        "jppfs_cor:NetCashProvidedByUsedInInvestmentActivities",
        "jppfs_cor:CashFlowsFromUsedInInvestingActivitiesIFRS",
    ],
    "financing_activities": [
        "jppfs_cor:NetCashProvidedByUsedInFinancingActivities",
        "jppfs_cor:CashFlowsFromUsedInFinancingActivitiesIFRS",
    ],
    "effect_of_exchange_rate_changes": [
        "jppfs_cor:EffectOfExchangeRateChangeOnCashAndCashEquivalents",
        "jppfs_cor:EffectOfExchangeRateChangesOnCashAndCashEquivalentsIFRS",
    ],
    "net_increase_in_cash": [
        "jppfs_cor:NetIncreaseDecreaseInCashAndCashEquivalents",
        "jppfs_cor:IncreaseDecreaseInCashAndCashEquivalentsIFRS",
    ],
    "cash_at_beginning": [
        "jppfs_cor:CashAndCashEquivalents",
        "jppfs_cor:CashAndCashEquivalentsIFRS",
    ],
    "cash_at_end": [
        "jppfs_cor:CashAndCashEquivalents",
        "jppfs_cor:CashAndCashEquivalentsIFRS",
    ],
}

# Additional useful elements
ADDITIONAL_ELEMENTS: Dict[str, List[str]] = {
    "number_of_employees": [
        "jpcrp_cor:NumberOfEmployees",
        "jpcrp_cor:NumberOfEmployeesIFRS",
    ],
    "number_of_shares_outstanding": [
        "jpdei_cor:IssuedSharesTotalNumberOfSharesDEI",
        "jpcrp_cor:TotalNumberOfIssuedShares",
    ],
    "dividend_per_share": [
        "jppfs_cor:DividendPaidPerShare",
        "jpcrp_cor:AnnualDividendPerShare",
    ],
}