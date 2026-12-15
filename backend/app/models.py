#Import SQLAlchemy tools
from sqlalchemy import(
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime, 
    ForeignKey,
    Float, 
    UniqueConstraint
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

#Import database Base class
from backend.app.database import Base

#GAME MODEL - Stores general video game information
class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)

    #External RAWG game identifier
    rawg_id = Column(Integer, unique=True, nullable=True)

    title = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    release_date = Column(Date, nullable=True)
    cover_image = Column(String(500), nullable=True)

    #Cached external API information
    metadate_cached_at = Column(DateTime(timezone=True), nullable=True)

    #Relationship with personal library entries
    user_games = relationship("UserGame", back_populates="game")

#USER GAME MODEL - Tracks games in a users personal library
class UserGame(Base):
    __tablename__ = "user_games"

    id = Column(Integer, primary_key=True, index=True)

    game_id = Column(Integer, ForeignKey("games.id"), nullable=False)

    #Platform and play status
    platform = Column(String(100), nullable=False)

    status = Column(String(30), nullable=False, default="backlog")

    date_added = Column(DateTime(timezone=True), server_default=func.now())

    #Relationships
    game = relationship("Game", back_populates="user_games")