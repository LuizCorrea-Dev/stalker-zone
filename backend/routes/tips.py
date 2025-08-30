from fastapi import APIRouter, HTTPException, Query
from ..models import SurvivalTip, SurvivalTipCreate
from typing import List, Optional
from datetime import datetime

router = APIRouter()

from ..server import db

@router.get("/tips", response_model=List[SurvivalTip])
async def get_survival_tips(
    category: Optional[str] = Query(None, description="Filter by category"),
    featured: Optional[bool] = Query(None, description="Filter featured tips"),
    limit: int = Query(20, description="Limit number of results")
):
    """Get survival tips with optional filtering"""
    try:
        query = {}
        if category and category != "All":
            query["category"] = category
        if featured is not None:
            query["featured"] = featured
            
        tips = await db.survival_tips.find(query, {"_id": 0}).sort("date", -1).limit(limit).to_list(limit)
        return [SurvivalTip(**tip) for tip in tips]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching tips: {str(e)}")

@router.get("/tips/categories", response_model=List[str])
async def get_tip_categories():
    """Get available tip categories"""
    try:
        categories = await db.survival_tips.distinct("category")
        return sorted(categories)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching categories: {str(e)}")

@router.get("/tips/{tip_id}", response_model=SurvivalTip)
async def get_survival_tip(tip_id: str):
    """Get specific survival tip"""
    try:
        tip = await db.survival_tips.find_one({"id": tip_id}, {"_id": 0})
        if not tip:
            raise HTTPException(status_code=404, detail="Tip not found")
        return SurvivalTip(**tip)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching tip: {str(e)}")

@router.post("/tips", response_model=SurvivalTip)
async def create_survival_tip(tip_data: SurvivalTipCreate):
    """Create new survival tip"""
    try:
        tip_obj = SurvivalTip(**tip_data.dict())
        await db.survival_tips.insert_one(tip_obj.dict())
        return tip_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating tip: {str(e)}")

@router.put("/tips/{tip_id}", response_model=SurvivalTip) 
async def update_survival_tip(tip_id: str, tip_update: SurvivalTipCreate):
    """Update survival tip"""
    try:
        tip_data = tip_update.dict()
        tip_data["updated_at"] = datetime.utcnow()
        
        result = await db.survival_tips.update_one(
            {"id": tip_id},
            {"$set": tip_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Tip not found")
        
        updated_tip = await db.survival_tips.find_one({"id": tip_id}, {"_id": 0})
        return SurvivalTip(**updated_tip)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating tip: {str(e)}")

@router.delete("/tips/{tip_id}")
async def delete_survival_tip(tip_id: str):
    """Delete survival tip"""
    try:
        result = await db.survival_tips.delete_one({"id": tip_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Tip not found")
        return {"message": "Tip deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting tip: {str(e)}")