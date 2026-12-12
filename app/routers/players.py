import sqlite3
from fastapi import APIRouter, Depends, HTTPException, status
from app.database import get_db
from app.schemas import PlayerCreate, PlayerBasic, PlayerDetail

router = APIRouter(prefix="/players", tags=["players"])

@router.get("", response_model=list[PlayerBasic], status_code=status.HTTP_200_OK)
def get_players(db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT id, name FROM players")
    rows = cursor.fetchall()
    return [dict(row) for row in rows]

@router.post("", response_model=PlayerBasic, status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("INSERT INTO players (name) VALUES (?)", (player.name,))
    db.commit()
    return {"id": cursor.lastrowid, "name": player.name}

@router.get("/{player_id}", response_model=PlayerDetail, status_code=status.HTTP_200_OK)
def get_player(player_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT id, name FROM players WHERE id = ?", (player_id,))
    player = cursor.fetchone()
    
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
        
    cursor.execute(
        "SELECT id, type, detail, timestamp, player_id FROM events WHERE player_id = ?",
        (player_id,)
    )
    events = [dict(row) for row in cursor.fetchall()]
    
    return {
        "id": player["id"],
        "name": player["name"],
        "events": events
    }