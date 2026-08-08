from .schemas import AutoDLJobCreateRequest
from .constants import Modality, DLArchitecture
from .exceptions import InvalidArchitectureError

def validate_modality_architecture(request: AutoDLJobCreateRequest):
    """
    Validates that the selected DL architecture matches the data modality.
    Enforces locked rule: Deep learning methods used appropriately.
    """
    arch = request.architecture  # <--- FIXED TYPO HERE (was request.archure)
    mod = request.modality
    
    if mod == Modality.IMAGE and arch not in [DLArchitecture.CNN, DLArchitecture.DAE, DLArchitecture.DBN]:
        raise InvalidArchitectureError(f"Architecture {arch.value} is not suitable for IMAGE modality. Use CNN, DAE, or DBN.")
        
    if mod == Modality.TIME_SERIES and arch not in [DLArchitecture.RNN, DLArchitecture.LSTM, DLArchitecture.DAE]:
        raise InvalidArchitectureError(f"Architecture {arch.value} is not suitable for TIME_SERIES modality. Use RNN, LSTM, or DAE.")