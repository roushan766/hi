import logging
from .schemas import AutoDLJobCreateRequest, AutoDLJobResponse
from .repository import AutoDLRepository
from .constants import JobStatus, DL_TRAINING_QUEUE
from .validators import validate_modality_architecture
from .exceptions import AutoDLException
from shared.queues.queue_client import QueueClient

logger = logging.getLogger(__name__)

class AutoDLService:
    def __init__(self, repo: AutoDLRepository, queue_client: QueueClient):
        self.repo = repo
        self.queue_client = queue_client

    def start_autodl_job(self, request: AutoDLJobCreateRequest) -> AutoDLJobResponse:
        # 1. Validate modality and architecture mapping
        validate_modality_architecture(request)
        
        # 2. Persist initial job state
        job_data = {
            "dataset_id": request.dataset_id,
            "modality": request.modality,
            "architecture": request.architecture,
            "gpu_id": request.gpu_id,
            "status": JobStatus.PENDING
        }
        job = self.repo.create_job(job_data)
        
        # 3. Dispatch to background GPU workers via shared/queues
        try:
            payload = {
                "job_id": job.id,
                "dataset_id": request.dataset_id,
                "modality": request.modality.value,
                "architecture": request.architecture.value,
                "max_epochs": request.max_epochs,
                "gpu_id": request.gpu_id
            }
            self.queue_client.publish(DL_TRAINING_QUEUE, payload)
        except Exception as e:
            logger.error(f"Failed to queue AutoDL job {job.id}: {str(e)}")
            self.repo.update_job_status(job.id, JobStatus.FAILED)
            raise AutoDLException("Failed to dispatch DL training job to GPU queue.")
            
        return AutoDLJobResponse(
            job_id=job.id,
            status=job.status,
            architecture=job.architecture
        )

    def get_job_status(self, job_id: str) -> AutoDLJobResponse:
        job = self.repo.get_job_by_id(job_id)
        return AutoDLJobResponse(
            job_id=job.id,
            status=job.status,
            architecture=job.architecture,
            best_model_id=job.best_model_id,
            metrics=job.metrics
        )