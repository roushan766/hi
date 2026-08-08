from fastapi import FastAPI
from app.core.database import Base, engine
from modules.autodl.router import router as autodl_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AutoDL Standalone API", version="2.0.0")

app.include_router(autodl_router, prefix="/api/v1/autodl", tags=["AutoDL"])

@app.get("/health")
def health_check():
    return {"status": "AutoDL Standalone is operational"}