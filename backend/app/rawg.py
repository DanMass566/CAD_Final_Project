import os 
import httpx

#RAWG API configuration
RAWG_API_URL = "https://api.rawg.io/api/games"
RAWG_API_KEY = os.getenv("RAWG_API_KEY")

#Searches RAWG for games matching the supplied search term
async def search_rawg_games(search_term: str):

    if not RAWG_API_KEY:
        raise ValueError("RAWG API key has not been configured.")

    #Perameters to send to RAWG
    params = {
        "key": RAWG_API_KEY,
        "search": search_term,
        "page_size": 10
    }

    #Send the request to RAWG
    async with httpx.AsyncClient() as client:
        response = await client.get(
            RAWG_API_URL,
            params=params,
            timeout=15.0
        )

        response.raise_for_status()

        data = response.json()

        #Return the game information
        games = []

        for game in data.get("results", []):
            games.append({
                "rawg_id": game.get("id"),
                "title": game.get("name"),
                "release_date": game.get("released"),
                "cover_image": game.get("background_image"),
            })

        return games