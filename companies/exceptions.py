class CompanyError(Exception):
    """Base exception for companies domain."""
    pass

class CompanyNotFound(CompanyError):
    """Raised when a company cannot be found."""
    pass

class CompanyCreateError(CompanyError):
    """Raised when company creation fails."""
    pass

class CompanyUpdateError(CompanyError):
    """Raised when update fails."""
    pass

class CompanyDeleteError(CompanyError):
    """Raised when deletion fails."""
    pass
