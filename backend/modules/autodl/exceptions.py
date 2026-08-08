class AutoDLException(Exception):
    """Base exception for autodl module."""
    pass

class AutoDLJobNotFoundError(AutoDLException):
    pass

class InvalidArchitectureError(AutoDLException):
    """Raised when an architecture is used for an unsupported modality."""
    pass

class GPUResourceUnavailableError(AutoDLException):
    pass