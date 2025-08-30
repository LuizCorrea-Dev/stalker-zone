from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models import ServerRules, ServerRulesCreate
from typing import List
from datetime import datetime
import os

router = APIRouter()

# Get MongoDB database from main app
from ..server import db

@router.get("/rules", response_model=ServerRules)
async def get_server_rules():
    """Get the current server rules"""
    try:
        rules = await db.server_rules.find_one({}, {"_id": 0})
        if not rules:
            # Return default rules if none exist
            raise HTTPException(status_code=404, detail="Server rules not found")
        return ServerRules(**rules)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching rules: {str(e)}")

@router.put("/rules", response_model=ServerRules) 
async def update_server_rules(rules_update: ServerRulesCreate):
    """Update server rules (admin only - add auth later)"""
    try:
        # Check if rules exist
        existing_rules = await db.server_rules.find_one({})
        
        if existing_rules:
            # Update existing rules
            rules_data = rules_update.dict()
            rules_data["updated_at"] = datetime.utcnow()
            
            await db.server_rules.update_one(
                {"id": existing_rules["id"]}, 
                {"$set": rules_data}
            )
            
            # Get updated rules
            updated_rules = await db.server_rules.find_one({"id": existing_rules["id"]}, {"_id": 0})
            return ServerRules(**updated_rules)
        else:
            # Create new rules
            rules_obj = ServerRules(**rules_update.dict())
            await db.server_rules.insert_one(rules_obj.dict())
            return rules_obj
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating rules: {str(e)}")

@router.post("/rules", response_model=ServerRules)
async def create_server_rules(rules_data: ServerRulesCreate):
    """Create initial server rules"""
    try:
        # Check if rules already exist
        existing_rules = await db.server_rules.find_one({})
        if existing_rules:
            raise HTTPException(status_code=400, detail="Server rules already exist. Use PUT to update.")
        
        rules_obj = ServerRules(**rules_data.dict())
        await db.server_rules.insert_one(rules_obj.dict())
        return rules_obj
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating rules: {str(e)}")