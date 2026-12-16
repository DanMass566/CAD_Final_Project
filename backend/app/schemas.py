#Import Pydantic tools for data validation
from pydantic import BaseModel, ConfigDict, Field
from datetime import date, datetime
from typing import Optional, Literal 


#GAME SCHEMAS
class GameCreate(BaseModel):
    #Information required when adding a game 
    title: str = Field(min_length=1, max_length=200)
    rawg_id: Optional[int] = None
    description: Optional[str] = None
    release_date: Optional[date] = None
    cover_image: Optional[str] = None

class GameUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = None
    release_date: Optional[date] = None
    cover_image: Optional [str] = None

class GameResponse(BaseModel):
    id: int
    rawg_id: Optional[int]
    title: str
    description: Optional[str]
    release_date: Optional[date]
    cover_image: Optional[str]

    model_config = ConfigDict(from_attributes=True)

#User Game Schemas

#Only permitted statuses
GameStatus = Literal["backlog", "playing", "completed", "dropped"]

class UserGameCreate(BaseModel):
    game_id: int
    platform: str = Field(min_length=1, max_length=100)
    status: GameStatus = "backlog"

class UserGameUpdate(BaseModel):
    platform: Optional[str] = Field(default=None, min_length=1, max_length=100)
    status: Optional[GameStatus] = None

class UserGameResponse(BaseModel):
    id: int
    game_id: int
    platform: str
    status: str
    date_added: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)