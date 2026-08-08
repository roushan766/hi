from sqlalchemy.orm import Session
from .models import AutoDLJob
from .exceptions import AutoDLJobNotFoundError

class AutoDLRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_job(self, job_data: dict) -> AutoDLJob:
        job = AutoDLJob(**job_data)
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)
        return job

    def get_job_by_id(self, job_id: str) -> AutoDLJob:
        job = self.db.query(AutoDLJob).filter(AutoDLJob.id == job_id).first()
        if not job:
            raise AutoDLJobNotFoundError(f"AutoDL Job {job_id} not found.")
        return job

    def update_job_status(self, job_id: str, status: str, best_model_id: str = None, metrics: dict = None):
        job = self.get_job_by_id(job_id)
        job.status = status
        if best_model_id:
            job.best_model_id = best_model_id
        if metrics:
            job.metrics = metrics
        self.db.commit()
        return job