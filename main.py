from fastapi.middleware.cors import CORSMiddleware # fastapi.middleware.cors is a module that provides Cross-Origin Resource Sharing (CORS) middleware for FastAPI applications. CORS is a security feature implemented by web browsers that restricts web pages from making requests to a different domain than the one that served the web page. The CORSMiddleware allows you to configure which domains are allowed to access your FastAPI API, enabling cross-origin requests from those domains.
import sqlite3 #sqlite3 is a module that provides a lightweight disk-based database that doesn't require a separate server process. It allows you to create, read, update, and delete data in a SQLite database using SQL queries. In this code, sqlite3 is used to connect to the "players.db" database and perform operations on the "players" table.
from fastapi import FastAPI, HTTPException #fastapi is a modern, fast (high-performance) web framework for building APIs with Python 3.6+ based on standard Python type hints. FastAPI allows you to define API endpoints, handle requests and responses, and manage application logic in a simple and efficient way. HTTPException is a class provided by FastAPI that allows you to raise HTTP errors with specific status codes and messages when certain conditions are not met in your API endpoints.
from pydantic import BaseModel, Field 
#pydantic is a data validation and settings management library for Python. It allows you to define data models using Python classes and type annotations, and it automatically validates the data against the defined types and constraints. 
#BaseModel is a base class provided by pydantic that is used to create data models for request bodies in FastAPI endpoints. Field is a function that allows you to specify additional validation rules and metadata for individual fields in the data model.
import logging
import os
# notes are for me to not forget what each module does :)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s" 
)

logger = logging.getLogger(__name__)

app = FastAPI() #app is an instance of the FastAPI class, which represents the FastAPI application. It is used to define API endpoints, handle requests and responses, and manage application logic. The app instance is the main entry point for the FastAPI application and is used to register routes, middleware, and other components.

app.add_middleware( #this portion of code adds middleware to the FastAPI application. Middleware is a way to process requests and responses globally before they reach the endpoint or after they leave the endpoint. In this case, the CORSMiddleware is added to handle Cross-Origin Resource Sharing (CORS) for the application. The configuration allows requests from any origin ("*") and permits GET methods and any headers in the requests. This is useful for enabling cross-origin requests from different domains, which is common in web applications that consume APIs from different sources.
    CORSMiddleware, #CORS stands for Cross-Origin Resource Sharing. It is a security feature implemented by web browsers that restricts web pages from making requests to a different domain than the one that served the web page. CORS is used to control which domains are allowed to access resources on a server, preventing unauthorized access and potential security risks. In this code, the CORSMiddleware is added to the FastAPI application to handle CORS and allow cross-origin requests from any origin.
    allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","), # configure the application through environment variables during cloud deployment.
    allow_methods=["GET", "POST", "PUT", "DELETE"], # allow_methods specifies the HTTP methods that are allowed for cross-origin requests. In this case, only GET and POST methods are allowed. This means that clients from different origins can make GET and POST requests to the FastAPI application, but other methods like PUT, DELETE, etc., will not be allowed for cross-origin requests.
    allow_headers=["*"],
)

DATABASE_NAME = os.getenv("DATABASE_NAME", "players.db")
class PlayerCreate(BaseModel): #this portion of code defines a Pydantic model called PlayerCreate, which is used to validate and serialize the data for creating a new player. The model inherits from BaseModel, which provides the necessary functionality for data validation and serialization. The PlayerCreate model has four fields: name, wins, losses, and kills. Each field has specific validation rules defined using the Field function. The name field must be a string with a minimum length of 1 and a maximum length of 30 characters. The wins, losses, and kills fields must be integers greater than or equal to 0. This model is used in the FastAPI endpoints to ensure that the incoming data for creating a player meets the specified requirements.
    name: str = Field(min_length=1, max_length=30)
    wins: int = Field(ge=0)
    losses: int = Field(ge=0)
    kills: int = Field(ge=0)

players = { # players is a dictionary that stores information about each player. The keys are the player IDs, and the values are dictionaries containing the player's information.
    1: {"name": "Dragon99", "wins": 25, "losses": 10},
    2: {"name": "ShadowX", "wins": 40, "losses": 15},
    3: {"name": "Ken", "wins": 60, "losses": 20}
}

 # from here on out, app.get() is used to define the API endpoints for the FastAPI application. Each endpoint corresponds to a specific URL path and HTTP method (GET, POST, PUT, DELETE) and defines the logic for handling requests and responses related to players and the database. The endpoints allow users to retrieve player information, create new players, update existing players, delete players, and interact with the SQLite database for persistent storage of player data.



@app.get("/")
def home():
    return {"message": "Game Analytics API is running"}

@app.get("/players")
def get_players(min_wins: int = 0):
    filtered_players = {}

    for player_id, player in players.items():
        if player["wins"] >= min_wins:
            filtered_players[player_id] = player

    return filtered_players

@app.get("/players/{player_id}")
def get_player(player_id: int):

    if player_id not in players:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    player = players[player_id]

    total_games = player["wins"] + player["losses"]

    if total_games == 0:
        win_rate = 0
    else:
        win_rate = round(
            player["wins"] / total_games * 100, 2
        )

    if total_games == 0:
        kills_per_game = 0
    else:
        kills_per_game = round(player.get("kills", 0) / total_games, 2)

    return {
        "name": player["name"],
        "wins": player["wins"],
        "losses": player["losses"],
        "kills": player.get("kills", 0),
        "win_rate": win_rate,
        "kills_per_game": kills_per_game
    }
    

    
@app.post("/players")
def create_player(player: PlayerCreate):
    new_id = max(players.keys(), default=0) + 1

    players[new_id] = {
        "name": player.name,
        "wins": player.wins,
        "losses": player.losses,
        "kills": player.kills
    }

    return {
        "message": "Player created successfully",
        "player_id": new_id
    }

@app.put("/players/{player_id}")
def update_player(player_id: int, player: PlayerCreate):

    if player_id not in players:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    players[player_id] = {
        "name": player.name,
        "wins": player.wins,
        "losses": player.losses,
        "kills": player.kills
    }

    return {"message": "Player updated successfully"} 

@app.delete("/players/{player_id}")
def delete_player(player_id: int):

    if player_id not in players:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    del players[player_id]

    return {"message": "Player deleted successfully"}

@app.get("/database/players/{player_id}")
def get_database_player(player_id: int):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM players WHERE id = ?",
        (player_id,)
    )

    player = cursor.fetchone()
    connection.close()

    if player is None:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )
    total_games = player[2] + player[3]

    if total_games > 0:
        win_rate = (player[2] / total_games) * 100
        kills_per_game = player[4] / total_games

    else:
        win_rate = 0
        kills_per_game = 0

    return {
        "id": player[0],
        "name": player[1],
        "wins": player[2],
        "losses": player[3],
        "kills": player[4],
        "win_rate": win_rate,
        "kills_per_game": kills_per_game
    }

@app.post("/database/players", status_code=201)
def create_database_player(player: PlayerCreate):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO players (name, wins, losses, kills) VALUES (?, ?, ?, ?)",
        (player.name, player.wins, player.losses, player.kills)
    )

    new_player_id = cursor.lastrowid

    connection.commit()
    logger.info("Player created successfully")
    connection.close()

    return {
        "id": new_player_id,
        "message": "Player created successfully"
    }

@app.get("/database/players")
def get_all_database_players():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM players")
    players = cursor.fetchall()
    
    connection.close()

    player_list = []

    for player in players:
        player_list.append({
        "id": player[0],
        "name": player[1],
        "wins": player[2],
        "losses": player[3],
        "kills": player[4]
    })
    return player_list

@app.put("/database/players/{player_id}")
def update_database_player(player_id: int, player: PlayerCreate):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE players
        SET name = ?, wins = ?, losses = ?, kills = ?
        WHERE id = ?
        """,
        (
            player.name,
            player.wins,
            player.losses,
            player.kills,
            player_id
        )
    )

    rows_updated = cursor.rowcount

    if rows_updated == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    connection.commit()
    logger.info("Player updated successfully")
    connection.close()

    return {
        "id": player_id,
        "message": "Player updated successfully"
    }

@app.delete("/database/players/{player_id}")
def delete_database_player(player_id: int):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM players WHERE id = ?",
        (player_id,)
    )

    rows_deleted = cursor.rowcount

    if rows_deleted == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    connection.commit()
    logger.info("Player deleted successfully")
    connection.close()

    return {
        "id": player_id,
        "message": "Player deleted successfully"
    }

@app.get("/dashboard", include_in_schema=False)
def dashboard():
    return FileResponse("frontend/index.html")

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend") 
