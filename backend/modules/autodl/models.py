from app.core.database import Base
from sqlalchemy import Column, String, Enum, JSON, DateTime, Integer
import uuid
from datetime import datetime
from .constants import JobStatus, Modality, DLArchitecture

class AutoDLJob(Base):
    __tablename__ = "autodl_jobs"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    dataset_id = Column(String, nullable=False)
    modality = Column(Enum(Modality), nullable=False)
    architecture = Column(Enum(DLArchitecture), nullable=False)
    status = Column(Enum(JobStatus), default=JobStatus.PENDING)
    best_model_id = Column(String, nullable=True)
    metrics = Column(JSON, nullable=True)
    gpu_id = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)