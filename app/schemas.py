from pydantic import BaseModel, Field

class PlayerCreate(BaseModel):
    name: str = Field(..., min_length=1)

class PlayerBasic(BaseModel):
    id: int
    name: str

class EventCreate(BaseModel):
    type: str = Field(..., min_length=1)
    detail: str = Field(..., min_length=1)

class EventResponse(BaseModel):
    id: int
    type: str
    detail: str
    timestamp: str
    player_id: int

class PlayerDetail(BaseModel):
    id: int
    name: str
    events: list[EventResponse] = []