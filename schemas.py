from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class VenueBase(BaseModel):
    name: str
    owner: str
    phone_number: str

class VenueCreate(VenueBase):
    pass

class Venue(VenueBase):
    id: int
    class Config:
        from_attributes = True

class TalkBase(BaseModel):
    title: str
    description: str
    start_time: datetime
    end_time: datetime

class TalkCreate(TalkBase):
    speaker_id: int
    venue_id: Optional[int] = None

class Talk(TalkBase):
    id: int
    speaker_id: int
    venue_id: Optional[int] = None
    class Config:
        from_attributes = True

class SpeakerBase(BaseModel):
    name: str
    bio: str
    company: str

class SpeakerCreate(SpeakerBase):
    pass

class Speaker(SpeakerBase):
    id: int
    talks: List[Talk] = []
    class Config:
        from_attributes = True
