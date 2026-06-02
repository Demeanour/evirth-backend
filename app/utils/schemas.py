from pydantic import BaseModel
from typing import Optional
from datetime import datetime

"""
    This file is all about the database schemas 
"""
class EventCreate(BaseModel):
    name: str
    description: Optional[str]
    start_time: datetime
    venue: str
    status: str = 'upcoming'

class EventUpdate(EventCreate):
    last_updated: datetime

 
class ArtistCreate(BaseModel):
    name: str
    genre: Optional[str]
    
class FollowCreate(BaseModel):
    artist_id: str
    follwer_id: str
    
class VenueCreate(BaseModel):
    location: str
    name: str
    type: str
    
 
class DocumentSchema(BaseModel):
    pass
