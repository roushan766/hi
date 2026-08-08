
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from shared.queues.queue_client import QueueClient # Assumed shared queue infrastructure
from .service import AutoDLService
from .repository import AutoDLRepository

def get_autodl_service(db: Session = Depends(get_db)) -> AutoDLService:
    repo = AutoDLRepository(db)
    queue_client = QueueClient() # shared/queues provides the client, not the logic
    return AutoDLService(repo=repo, queue_client=queue_client)