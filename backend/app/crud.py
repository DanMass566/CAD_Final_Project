#Import SQLAlchemy Session and Models
from sqlalchemy.orm import Session 
from backend.app import models
from backend.app import schemas 

#GAME OPERATIONS

#CREATE - Add a new game to the database
def create_game(db: Session, game: schemas.GameCreate):
    db_game = models.Game(**game.model_dump())

    db.add(db_game)
    db.commit()
    db.refresh(db_game)

    return db_game

#READ - Retrieve all games
def get_games(db: Session):
    return db.query(models.Game).all()

#READ - Retrieve one game by ID
def get_game(db: Session, game_id: int):
    return db.query(models.Game).filter(
        models.Game.id == game_id
    ).first()

#UPDATE - Edit existing game information
def update_game(db: Session, game_id: int, game_data: schemas.GameUpdate):
    db_game = get_game(db, game_id)

    if db_game is None:
        return None

    for key, value in game_data.model_dump(exclude_unset=True).items():
        setattr(db_game, key, value)

    db.commit()
    db.refresh(db_game)

    return db_game

#DELETE - Remove a game 
def delete_game(db: Session, game_id: int):
    db_game = get_game(db, game_id)

    if db_game is None:
        return None

    #Prevent deletion while library entries reference the game
    if db_game.user_games:
        return False

    db.delete(db_game)
    db.commit()

    return db_game

#USER GAME OPERATIONS

#CREATE - Add a game to personal library
def create_user_game(db: Session, user_game: schemas.UserGameCreate):
    db_entry = models.UserGame(**user_game.model_dump())

    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)

    return db_entry

#READ - Retrieve entire personal library
def get_user_games(db: Session):
    return db.query(models.UserGame).all()

#READ - Retrieve one library entry
def get_user_game(db: Session, entry_id: int):
    return db.query(models.UserGame).filter(
        models.UserGame.id == entry_id
    ).first()

#UPDATE - Change platform or status
def update_user_game(
        db: Session,
        entry_id: int,
        update_data: schemas.UserGameUpdate
):
    db_entry = get_user_game(db, entry_id)

    if db_entry is None:
        return None

    changes = update_data.model_dump(exclude_unset=True)

    for key, value in changes.items():
        setattr(db_entry, key, value)

        db.commit()
        db.refresh(db_entry)

        return db_entry

#DELETE - Remove a game from personal library
def delete_user_game(db: Session, entry_id: int):
    db_entry = get_user_game(db, entry_id)

    if db_entry is None: 
        return None

    db.delete(db_entry)
    db.commit()

    return db_entry