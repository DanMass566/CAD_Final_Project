import pytest

#TEST 1 - check that the API is running
def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

#TEST 2 - Create a new game 
def test_create_game(client):
    response = client.post(
        "/games/",
        json={
            "title": "Minecraft",
            "description": "A sandbox adventure game"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Minecraft"

#TEST 3 - Retrieve all games
def test_get_games(client):
    client.post(
        "/games/",
        json={"title": "Minecraft"}
    )

    response = client.get("/games/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Minecraft"

#TEST 4 - Update a game 
def test_update_game(client):
    create_response = client.post(
        "/games/",
        json={"title": "Minecraft"}
    )

    game_id = create_response.json()["id"]

    response = client.put(
        f"/games/{game_id}",
        json={"title": "Minecraft Dungeons"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Minecraft Dungeons"

#TEST 5 - Reject a game with an empty title
def test_create_game_invalid_title(client):
    response = client.post(
        "/games/",
        json={"title": ""}
    )

    assert response.status_code == 422

#TEST 6 - Add a game to the personal library
def test_add_to_library(client):
    game_response = client.post(
        "/games/",
        json={"title": "Elden Ring"}
    )

    game_id = game_response.json()["id"]

    response = client.post(
        "/library/",
        json={
            "game_id": game_id,
            "platform": "PC",
            "status": "backlog"
        }
    )

    assert response.status_code == 201
    assert response.json()["platform"] == "PC"
    assert response.json()["status"] == "backlog"

#TEST 7 - Update a library entry
def test_update_library_entry(client):
    game_response = client.post(
        "/games/",
        json={"title": "Elden Ring"}
    )

    game_id = game_response.json()["id"]

    library_response = client.post(
        "/library/",
        json={
            "game_id": game_id,
            "platform": "PC",
            "status": "backlog"
        }
    )

    entry_id = library_response.json()["id"]

    response = client.patch(
        f"/library/{entry_id}",
        json={
            "platform": "PlayStation 5",
            "status": "playing"
        }
    )

    assert response.status_code == 200
    assert response.json()["platform"] == "PlayStation 5"
    assert response.json()["status"] == "playing"

#TEST 8 - Reject an invalid game status
def test_invalid_library_status(client):
    game_response = client.post(
        "/games/",
        json={"title": "Elden Ring"}
    )

    game_id = game_response.json()["id"]

    response = client.post(
        "/library/",
        json={
            "game_id": game_id,
            "platform": "PC",
            "status": "invalid_status"
        }
    )

    assert response.status_code == 422

#TEST 9 - Prevent deletion while game is in library
def test_prevent_game_deletion(client):
    game_response = client.post(
        "/games/",
        json={"title": "Minecraft"}
    )

    game_id = game_response.json()["id"]

    client.post(
        "/library/",
        json={
            "game_id": game_id,
            "platform": "PC",
            "status": "playing"
        }
    )

    response = client.delete(f"/games/{game_id}")

    assert response.status_code == 409

#TEST 10 - Reject an empty RAWG search
def test_empty_rawg_search(client):
    response = client.get("/rawg/search?query=")

    assert response.status_code == 400
    assert response.json()["detail"] == "Please enter a game name."