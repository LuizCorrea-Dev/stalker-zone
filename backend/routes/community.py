from fastapi import APIRouter, HTTPException
from ..models import ForumPost, ForumPostCreate, CommunityStats, CommunityStatsUpdate
from typing import List
from datetime import datetime

router = APIRouter()

from ..server import db

# Community Stats Endpoints
@router.get("/community/stats", response_model=CommunityStats)
async def get_community_stats():
    """Get community statistics"""
    try:
        stats = await db.community_stats.find_one({}, {"_id": 0})
        if not stats:
            # Return default stats if none exist
            default_stats = CommunityStats(
                member_count="1,247",
                online_count="89", 
                discord_link="https://discord.gg/chernobyl-survivors"
            )
            await db.community_stats.insert_one(default_stats.dict())
            return default_stats
        return CommunityStats(**stats)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching community stats: {str(e)}")

@router.put("/community/stats", response_model=CommunityStats)
async def update_community_stats(stats_update: CommunityStatsUpdate):
    """Update community statistics"""
    try:
        existing_stats = await db.community_stats.find_one({})
        
        if existing_stats:
            # Update existing stats
            update_data = {k: v for k, v in stats_update.dict().items() if v is not None}
            update_data["updated_at"] = datetime.utcnow()
            
            await db.community_stats.update_one(
                {"id": existing_stats["id"]},
                {"$set": update_data}
            )
            
            updated_stats = await db.community_stats.find_one({"id": existing_stats["id"]}, {"_id": 0})
            return CommunityStats(**updated_stats)
        else:
            # Create new stats
            stats_obj = CommunityStats(**stats_update.dict())
            await db.community_stats.insert_one(stats_obj.dict())
            return stats_obj
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating community stats: {str(e)}")

# Forum Posts Endpoints
@router.get("/community/posts", response_model=List[ForumPost])
async def get_forum_posts(limit: int = 10):
    """Get recent forum posts"""
    try:
        posts = await db.forum_posts.find({}, {"_id": 0}).sort("last_activity", -1).limit(limit).to_list(limit)
        return [ForumPost(**post) for post in posts]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching forum posts: {str(e)}")

@router.get("/community/posts/{post_id}", response_model=ForumPost)
async def get_forum_post(post_id: str):
    """Get specific forum post"""
    try:
        post = await db.forum_posts.find_one({"id": post_id}, {"_id": 0})
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        return ForumPost(**post)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching post: {str(e)}")

@router.post("/community/posts", response_model=ForumPost)
async def create_forum_post(post_data: ForumPostCreate):
    """Create new forum post"""
    try:
        post_obj = ForumPost(**post_data.dict())
        await db.forum_posts.insert_one(post_obj.dict())
        return post_obj
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating post: {str(e)}")

@router.put("/community/posts/{post_id}/reply")
async def add_reply_to_post(post_id: str):
    """Increment reply count for a forum post"""
    try:
        result = await db.forum_posts.update_one(
            {"id": post_id},
            {
                "$inc": {"replies": 1},
                "$set": {"last_activity": datetime.utcnow()}
            }
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Post not found")
        
        return {"message": "Reply added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding reply: {str(e)}")

@router.delete("/community/posts/{post_id}")
async def delete_forum_post(post_id: str):
    """Delete forum post"""
    try:
        result = await db.forum_posts.delete_one({"id": post_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Post not found")
        return {"message": "Post deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting post: {str(e)}")