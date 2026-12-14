from modulefinder import test #import the test module from the modulefinder package. This is used to find and load modules for testing purposes.
from urllib import response

from fastapi.testclient import TestClient #fastapi.testclient is a module that provides a test client for testing FastAPI applications. It allows you to simulate HTTP requests and responses to your FastAPI endpoints without running a live server. This is useful for unit testing and integration testing of your FastAPI application.
from main import app
import sqlite3
import main #main is the main module of the application that contains the FastAPI app and the database connection. It is imported here to access the app and the database for testing purposes.
import pytest #pytest is a testing framework for Python that allows you to write test cases and run them easily. It provides features like fixtures, parameterized tests, and assertions to help you write effective tests for your code.

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200

def test_negative_wins():
    response = client.post(
        "/database/players",
        json={
            "name": "TestPlayer",
            "wins": -10,
            "losses": 5,
            "kills": 20
        }
    )

    assert response.status_code == 422

def test_database_setup(tmp_path):
    test_db = tmp_path / "test_players.db"

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE players (
            id INTEGER PRIMARY KEY,
            name TEXT,
            wins INTEGER,
            losses INTEGER,
            kills INTEGER
        )
    """)

    connection.commit()
    connection.close()

    assert test_db.exists()
    
def test_create_player(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "TestWarrior",
            "wins": 10,
            "losses": 5,
            "kills": 30
        }
    )

    assert response.status_code == 201

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name, wins, losses, kills FROM players WHERE name = ?",
        ("TestWarrior",)
    )

    player = cursor.fetchone()
    connection.close()

    assert player == ("TestWarrior", 10, 5, 30)
def test_get_player(test_db):
    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO players (name, wins, losses, kills) VALUES (?, ?, ?, ?)",
        ("TestWarrior", 10, 5, 30)
    )

    player_id = cursor.lastrowid
    connection.commit()
    connection.close()

    response = client.get(f"/database/players/{player_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "TestWarrior"
    assert response.json()["wins"] == 10
    assert response.json()["losses"] == 5
    assert response.json()["kills"] == 30
    

def test_update_player(test_db):
    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO players (name, wins, losses, kills) VALUES (?, ?, ?, ?)",
        ("TestWarrior", 10, 5, 30)
    )

    player_id = cursor.lastrowid
    connection.commit()
    connection.close()

    response = client.put(
        f"/database/players/{player_id}",
        json={
            "name": "TestWarrior",
            "wins": 25,
            "losses": 5,
            "kills": 50
        }
    )

    assert response.status_code == 200

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT wins, kills FROM players WHERE id = ?",
        (player_id,)
    )

    player = cursor.fetchone()
    connection.close()

    assert player == (25, 50)
def test_delete_player(test_db):
    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO players (name, wins, losses, kills) VALUES (?, ?, ?, ?)",
        ("TestWarrior", 10, 5, 30)
    )

    player_id = cursor.lastrowid
    connection.commit()
    connection.close()

    response = client.delete(
        f"/database/players/{player_id}"
    )

    assert response.status_code == 200

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM players WHERE id = ?",
        (player_id,)
    )

    player = cursor.fetchone()
    connection.close()

    assert player is None
@pytest.fixture
def test_db(tmp_path, monkeypatch): # This fixture sets up a temporary SQLite database for testing purposes. It creates a new database file in a temporary directory, initializes the players table, and patches the main module to use this test database instead of the production database. The fixture returns the path to the test database for use in individual test cases.

    db_path = tmp_path / "test_players.db"

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE players (
            id INTEGER PRIMARY KEY,
            name TEXT,
            wins INTEGER,
            losses INTEGER,
            kills INTEGER
        )
    """)

    connection.commit()
    connection.close()

    monkeypatch.setattr(main, "DATABASE_NAME", str(db_path))

    return db_path

def test_get_nonexistent_player(test_db):
    response = client.get("/database/players/99999")

    assert response.status_code == 404 # verify that the response status code is 404 for a nonexistent player

def test_negative_kills(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "TestWarrior",
            "wins": 10,
            "losses": 5,
            "kills": -50
        }
    )

    assert response.status_code == 422   #422 = Unprocessable Entity

def test_empty_player_name(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "",
            "wins": 10,
            "losses": 5,
            "kills": 30
        }
    )

    assert response.status_code == 422   #422 = Unprocessable Entity

def test_filter_players(monkeypatch):
    test_players = {
        1: {"name": "Player1", "wins": 10, "losses": 2, "kills": 30},
        2: {"name": "Player2", "wins": 3, "losses": 5, "kills": 15},
        3: {"name": "Player3", "wins": 7, "losses": 4, "kills": 20}
    }
    monkeypatch.setattr(main, "players", test_players)

    response = client.get("/players?min_wins=5")

    assert response.status_code == 200

    players = response.json()

    assert len(players) == 2
    assert "1" in players
    assert "3" in players
    assert "2" not in players

def test_player_statistics(monkeypatch):
    test_players = {
        1: {
            "name": "Player1",
            "wins": 8,
            "losses": 2,
            "kills": 50
        }
    }
    monkeypatch.setattr(main, "players", test_players)

    response = client.get("/players/1")

    assert response.status_code == 200

    statistics = response.json()

    assert statistics["win_rate"] == 80.0
    assert statistics["kills_per_game"] == 5.0

def test_player_zero_games(monkeypatch):
    test_players = {
        1: {
            "name": "NewPlayer",
            "wins": 0,
            "losses": 0,
            "kills": 0
        }
    }
    monkeypatch.setattr(main, "players", test_players)

    response = client.get("/players/1")

    assert response.status_code == 200

    statistics = response.json()

    assert statistics["win_rate"] == 0.0
    assert statistics["kills_per_game"] == 0.0

def test_player_not_found(monkeypatch):
    monkeypatch.setattr(main, "players", {})

    response = client.get("/players/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Player not found"

def test_invalid_wins_type(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "TestPlayer",
            "wins": "hello",  # Invalid type: string instead of integer
            "losses": 5,
            "kills": 20
        }
    )

    assert response.status_code == 422  # Unprocessable Entity

def test_string_to_integer(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "TestPlayer",
            "wins": "10",  # String that can be converted to integer
            "losses": 5,
            "kills": 20
        }
    )

    assert response.status_code == 201  # Created
    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT wins FROM players WHERE name = ?",
        ("TestPlayer",)
    )

    result = cursor.fetchone()
    connection.close()

    assert result is not None
    assert result[0] == 10  # Ensure the value is stored as an integer
    assert isinstance(result[0], int)  # Ensure the value is of type integer

def test_create_player_response(test_db):
    response = client.post(
        "/database/players",
        json={
            "name": "Knight",
            "wins": 15,
            "losses": 5,
            "kills": 60
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert isinstance(data["id"], int)
    assert data["id"] > 0
    assert data["message"] == "Player created successfully"

def test_create_and_get_player(test_db):
    # Create a new player
    create_response = client.post(
        "/database/players",
        json={
            "name": "Warrior",
            "wins": 20,
            "losses": 5,
            "kills": 100
        }
    )

    assert create_response.status_code == 201

    # Get the player ID from the creation response
    player_id = create_response.json()["id"]

    # Retrieve the player using the ID
    response = client.get(
        f"/database/players/{player_id}"
    )

    assert response.status_code == 200

    # Verify the retrieved player data
    player = response.json()

    assert player["name"] == "Warrior"
    assert player["wins"] == 20
    assert player["losses"] == 5
    assert player["kills"] == 100

def test_complete_player_lifecycle(test_db):
    # Create a new player
    response = client.post(
        "/database/players",
        json={
            "name": "Knight",
            "wins": 10,
            "losses": 5,
            "kills": 30
        }
    )

    assert response.status_code == 201
    player_id = response.json()["id"]

    # read the player
    response = client.get(f"/database/players/{player_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Knight"

    # update the player
    response = client.put(
        f"/database/players/{player_id}",
        json={
            "name": "Knight",
            "wins": 25,
            "losses": 5,
            "kills": 60
        }
    )
    assert response.status_code == 200

    # verify the update
    response = client.get(f"/database/players/{player_id}")

    assert response.status_code == 200
    assert response.json()["wins"] == 25
    assert response.json()["kills"] == 60

    #delete the player
    response = client.delete(f"/database/players/{player_id}")

    assert response.status_code == 200

    #verify the deletion
    response = client.get(f"/database/players/{player_id}")

    assert response.status_code == 404

def test_create_dictionary_player(monkeypatch):
    monkeypatch.setattr(main, "players", {})

    response = client.post(
        "/players",
        json={
            "name": "Warrior",
            "wins": 10,
            "losses": 5,
            "kills": 30
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["player_id"] == 1
    assert data["message"] == "Player created successfully"

    assert main.players[1]["name"] == "Warrior"
    assert main.players[1]["wins"] == 10

def test_update_dictionary_player(monkeypatch):
    test_players = {
        1: {"name": "Warrior", "wins": 10, "losses": 5, "kills": 30}
    }
    monkeypatch.setattr(main, "players", test_players)

    response = client.put(
        "/players/1",
        json={
            "name": "Warrior",
            "wins": 25,
            "losses": 5,
            "kills": 60
        }
    )

    assert response.status_code == 200

    assert main.players[1]["wins"] == 25
    assert main.players[1]["kills"] == 60

def test_delete_dictionary_player(monkeypatch): 
    test_players = {
        1: {"name": "Warrior", "wins": 10, "losses": 5, "kills": 30}
    }
    monkeypatch.setattr(main, "players", test_players)

    response = client.delete("/players/1")

    assert response.status_code == 200

    assert response.json()["message"] == "Player deleted successfully"
    assert 1 not in main.players

def test_delete_nonexistent_dictionary_player(monkeypatch):
    monkeypatch.setattr(main, "players", {})

    response = client.delete("/players/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Player not found"

def test_update_nonexistent_dictionary_player(monkeypatch):
    monkeypatch.setattr(main, "players", {})

    response = client.put(
        "/players/999",
        json={
            "name": "Warrior",
            "wins": 10,
            "losses": 5,
            "kills": 30
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Player not found"