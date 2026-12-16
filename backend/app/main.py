#Import FastAPI to create REST API
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

#Database, models, schemas and CRUD function imports
from backend.app.database import engine, Base, get_db
from backend.app import models, schemas, crud

#RAWG search
from backend.app.rawg import search_rawg_games

import httpx

#Create application instance
app = FastAPI(
    title ="GameLogged API",
    description="A personal video game library and tracking application.",
    version="1.0.0"
)

#Allow frontend to communicate with backend 
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://cad-final-project.vercel.app"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

#Create database tables if they don't already exist
Base.metadata.create_all(bind=engine)

#ENDPOINTS
@app.get("/")
def home():
    return{
        "message": "Welcome to GameLogged!",
        "status": "API is running"
    }

#Health check endpoint
@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }

#GAME ENDPOINTS

#CREATE - Add a game to the database
@app.post("/games/", response_model=schemas.GameResponse, status_code=201)
def create_game(game: schemas.GameCreate, db: Session = Depends(get_db)):
    return crud.create_game(db, game)

#READ - Get all available games 
@app.get("/games/", response_model=list[schemas.GameResponse])
def read_games(db: Session = Depends(get_db)):
    return crud.get_games(db)

#READ - Get one game
@app.get("/games/{game_id}", response_model=schemas.GameResponse)
def read_game(game_id: int, db: Session = Depends(get_db)):
    game = crud.get_game(db, game_id)

    if game is None:
        raise HTTPException(status_code=404, detail="Game not found.")

    return game

#UPDATE - Edit game information
@app.put("/games/{game_id}", response_model=schemas.GameResponse)
def edit_game(
    game_id: int,
    game_data: schemas.GameUpdate,
    db: Session = Depends(get_db)
):
    game = crud.update_game(db, game_id, game_data)

    if game is None:
        raise HTTPException(status_code=404, detail="Game not found.")

    return game

#DELETE - Remove a game from the database
@app.delete("/games/{game_id}")
def remove_game(game_id: int, db: Session = Depends(get_db)):
    result = crud.delete_game(db, game_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Game not found."
        )

    if result is False:
        raise HTTPException(
            status_code=409,
            detail="Remove this game from library before deleting"
        )

    return{"message": "Game deleted successfully."}

#PERSONAL LIBRARY ENDPOINTS
@app.post(
    "/library/",
    response_model=schemas.UserGameResponse,
    status_code=201
)
def add_to_library(
    entry: schemas.UserGameCreate,
    db: Session = Depends(get_db)
):
    #Check that selected game exists
    game = crud.get_game(db, entry.game_id)

    if game is None:
        raise HTTPException(status_code=404, detail="Game not found.")

    return crud.create_user_game(db, entry)

#READ - Retrieve the entire personal library
@app.get("/library/", response_model=list[schemas.UserGameResponse])
def read_library(db: Session = Depends(get_db)):
    return crud.get_user_games(db)


#READ - Retrieve one specific library entry
@app.get("/library/{entry_id}", response_model=schemas.UserGameResponse)
def read_library_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = crud.get_user_game(db, entry_id)

    if entry is None:
        raise HTTPException(status_code=404, detail="Library entry not found.")

    return entry


#UPDATE - Change platform or status 
@app.patch("/library/{entry_id}", response_model=schemas.UserGameResponse)
def edit_library_entry(
    entry_id: int,
    update_data: schemas.UserGameUpdate,
    db: Session = Depends(get_db)
):
    entry = crud.update_user_game(db, entry_id, update_data)

    if entry is None:
        raise HTTPException(status_code=404, detail="Library entry not found.")

    return entry

#DELETE - Remove a game from the personal library
@app.delete("/library/{entry_id}")
def remove_from_library(entry_id: int, db: Session = Depends(get_db)):
    entry = crud.delete_user_game(db, entry_id)

    if entry is None:
        raise HTTPException(status_code=404, detail="Library entry not found.")

    return {"message": "Game removed from your library"}


#RAWG Search endpoint
@app.get("/rawg/search")

#Searches RAWG for games matching user search
async def search_games(query: str):

    #Prevent empty searches
    if not query.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a game name."
        )

    try:
        games = await search_rawg_games(query)
        return games

    except ValueError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with RAWG."
        )
