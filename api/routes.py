from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os
import json
import logging
from datetime import datetime

from backend.config import INSTRUCTIONS_DIR, LOGS_DIR, PRICES

app = FastAPI(title="Repair Electronics API", version="1.0.0")

# CORS для Telegram WebApp
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://web.telegram.org", "https://telegram.org"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger = logging.getLogger(__name__)


class InstructionRequest(BaseModel):
    brand: str
    model: str
    category: str
    language: str = "ru"


@app.get("/")
async def root():
    return {"message": "Repair Electronics API", "status": "running"}


@app.get("/api/brands")
async def get_brands():
    """Получение списка доступных брендов"""
    try:
        if not INSTRUCTIONS_DIR.exists():
            return {"brands": []}
        
        brands = [
            d.name for d in INSTRUCTIONS_DIR.iterdir() 
            if d.is_dir() and not d.name.startswith('.')
        ]
        return {"brands": sorted(brands)}
    except Exception as e:
        logger.error(f"Error getting brands: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ... остальные эндпоинты
