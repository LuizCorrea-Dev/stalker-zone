from fastapi import APIRouter, HTTPException
from ..models import LoreChapter, LoreChapterCreate
from typing import List
from datetime import datetime

router = APIRouter()

from ..server import db

@router.get("/lore", response_model=List[LoreChapter])
async def get_lore_chapters():
    """Get all lore chapters ordered by sequence"""
    try:
        chapters = await db.lore_chapters.find({}, {"_id": 0}).sort("order", 1).to_list(100)
        return [LoreChapter(**chapter) for chapter in chapters]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching lore: {str(e)}")

@router.get("/lore/{chapter_id}", response_model=LoreChapter)
async def get_lore_chapter(chapter_id: str):
    """Get specific lore chapter"""
    try:
        chapter = await db.lore_chapters.find_one({"id": chapter_id}, {"_id": 0})
        if not chapter:
            raise HTTPException(status_code=404, detail="Chapter not found")
        return LoreChapter(**chapter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching chapter: {str(e)}")

@router.post("/lore", response_model=LoreChapter)
async def create_lore_chapter(chapter_data: LoreChapterCreate):
    """Create new lore chapter"""
    try:
        chapter_obj = LoreChapter(**chapter_data.dict())
        await db.lore_chapters.insert_one(chapter_obj.dict())
        return chapter_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating chapter: {str(e)}")

@router.put("/lore/{chapter_id}", response_model=LoreChapter)
async def update_lore_chapter(chapter_id: str, chapter_update: LoreChapterCreate):
    """Update lore chapter"""
    try:
        chapter_data = chapter_update.dict()
        chapter_data["updated_at"] = datetime.utcnow()
        
        result = await db.lore_chapters.update_one(
            {"id": chapter_id},
            {"$set": chapter_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Chapter not found")
        
        updated_chapter = await db.lore_chapters.find_one({"id": chapter_id}, {"_id": 0})
        return LoreChapter(**updated_chapter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating chapter: {str(e)}")

@router.delete("/lore/{chapter_id}")
async def delete_lore_chapter(chapter_id: str):
    """Delete lore chapter"""
    try:
        result = await db.lore_chapters.delete_one({"id": chapter_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Chapter not found")
        return {"message": "Chapter deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting chapter: {str(e)}")