from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List
import uuid
from datetime import datetime
from database import db, client

# Import route modules
from routes import rules, lore, tips, community

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create the main app without a prefix
app = FastAPI(title="Chernobyl Survivors API", description="S.T.A.L.K.E.R. DayZ Server API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Define Models for original endpoints
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

# Original routes
@api_router.get("/")
async def root():
    return {"message": "Chernobyl Survivors Server API - The Zone Awaits"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Health check endpoint
@api_router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "message": "The Zone is operational",
        "timestamp": datetime.utcnow()
    }

# Include all route modules
api_router.include_router(rules.router, tags=["Rules"])
api_router.include_router(lore.router, tags=["Lore"])
api_router.include_router(tips.router, tags=["Tips"])
api_router.include_router(community.router, tags=["Community"])

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()

# Health check endpoint
@api_router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "message": "The Zone is operational",
        "timestamp": datetime.utcnow()
    }