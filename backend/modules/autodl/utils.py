import json

def format_metrics_for_storage(metrics_dict: dict) -> str:
    """Helper to format metrics before DB storage."""
    return json.dumps(metrics_dict, default=str)

def generate_model_artifact_path(job_id: str, architecture: str) -> str:
    """Generates the storage path for the trained DL model artifact (e.g., PyTorch .pt) in shared/storage."""
    return f"autodl_artifacts/{job_id}/{architecture}_weights.pt"