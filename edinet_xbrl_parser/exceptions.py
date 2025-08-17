"""Custom exceptions for EDINET XBRL parser."""


class XBRLParseError(Exception):
    """Base exception for XBRL parsing errors."""
    pass


class ElementNotFoundError(XBRLParseError):
    """Raised when a required XBRL element is not found."""
    
    def __init__(self, element_name: str, context: str = ""):
        self.element_name = element_name
        self.context = context
        message = f"Element '{element_name}' not found"
        if context:
            message += f" in context '{context}'"
        super().__init__(message)


class InvalidXBRLFileError(XBRLParseError):
    """Raised when the XBRL file is invalid or corrupted."""
    pass


class TaxonomyNotSupportedError(XBRLParseError):
    """Raised when the XBRL taxonomy is not supported."""
    
    def __init__(self, taxonomy: str):
        self.taxonomy = taxonomy
        super().__init__(f"Taxonomy '{taxonomy}' is not supported")