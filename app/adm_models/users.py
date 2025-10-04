from app.models.main_model import MainModel
from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional

class GiveUserAccessModel(MainModel):
    access_name: str
    duration: int

class UserResponse(BaseModel):
    id: int
    first_name: Optional[str]
    last_name: Optional[str] 
    username: Optional[str]
    chat_id: int
    photo_url: Optional[str]
    is_banned: bool
    is_in_channel: bool
    created_at: datetime
    tz_offset: str
    profiles_num: int

    class Config:
        from_attributes = True

class UsersListResponse(BaseModel):
    users: List[UserResponse]
    total_count: int
    page: int
    page_size: int
    total_pages: int
