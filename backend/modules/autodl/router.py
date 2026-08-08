from fastapi import APIRouter, Depends, status, HTTPException
from .schemas import AutoDLJobCreateRequest, AutoDLJobResponse
from .dependencies import get_autodl_service
from .service import AutoDLService
from .exceptions import AutoDLException

router = APIRouter()

@router.post("/jobs", response_model=AutoDLJobResponse, status_code=status.HTTP_202_ACCEPTED)
async def create_autodl_job(
    request: AutoDLJobCreateRequest,
    autodl_service: AutoDLService = Depends(get_autodl_service)
):
    """
    Starts an automated Deep Learning training job (CNN, RNN, LSTM, DAE, DBN).
    Module-scoped API: POST /api/v1/autodl/jobs
    """
    try:
        return autodl_service.start_autodl_job(request)
    except AutoDLException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/jobs/{job_id}", response_model=AutoDLJobResponse, status_code=status.HTTP_200_OK)
async def get_autodl_job_status(
    job_id: str,
    autodl_service: AutoDLService = Depends(get_autodl_service)
):
    """
    Retrieves the status of an AutoDL job.
    Module-scoped API: GET /api/v1/autodl/jobs/{job_id}
    """
    try:
        return autodl_service.get_job_status(job_id)
    except AutoDLException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))