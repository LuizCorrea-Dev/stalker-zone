from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

# Server Rules Models
class RuleSection(BaseModel):
    id: int
    title: str
    description: str
    rules: List[str] = []

class ServerRules(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    subtitle: str
    sections: List[RuleSection]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ServerRulesCreate(BaseModel):
    title: str
    subtitle: str
    sections: List[RuleSection]

# Lore Models
class LoreChapter(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    chapter_id: int
    title: str
    text: str
    image_description: str
    order: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class LoreChapterCreate(BaseModel):
    chapter_id: int
    title: str
    text: str
    image_description: str
    order: int

# Survival Tips Models  
class SurvivalTip(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    excerpt: str
    content: str
    thumbnail: str
    author: str
    date: datetime
    category: str
    featured: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class SurvivalTipCreate(BaseModel):
    title: str
    excerpt: str
    content: str
    thumbnail: str
    author: str
    date: datetime
    category: str
    featured: bool = False

# Forum Post Models
class ForumPost(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    author: str
    replies: int = 0
    last_activity: datetime = Field(default_factory=datetime.utcnow)
    content: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ForumPostCreate(BaseModel):
    title: str
    author: str
    content: str = ""

# Community Stats Models
class CommunityStats(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    member_count: str
    online_count: str
    discord_link: str
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class CommunityStatsUpdate(BaseModel):
    member_count: Optional[str] = None
    online_count: Optional[str] = None
    discord_link: Optional[str] = None