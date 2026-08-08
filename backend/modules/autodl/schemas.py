from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from .constants import Modality, DLArchitecture, JobStatus

class AutoDLJobCreateRequest(BaseModel):
    dataset_id: str
    target_column: Optional[str] = None # None for unsupervised (DAE, DBN)
    modality: Modality
    architecture: DLArchitecture
    max_epochs: int = Field(default=50, ge=1, le=1000)
    gpu_id: int = Field(default=0, ge=0, le=7) # Assume multi-GPU node

class AutoDLJobResponse(BaseModel):
    job_id: str
    status: JobStatus
    architecture: DLArchitecture
    best_model_id: Optional[str] = None
    metrics: Optional[Dict[str, Any]] = None