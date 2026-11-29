class TaskAnalysisError(Exception):
    """Base exception for task analysis errors."""
    pass


class ProviderUnavailableError(TaskAnalysisError):
    """Raised when the analysis provider is unavailable."""
    pass
