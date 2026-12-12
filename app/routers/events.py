import sqlite3
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status # type: ignore
from app.database import get_db
from app.schemas import EventCreate, EventResponse

router = APIRouter(tags=["events"])

ALLOWED_EVENT_TYPES = {"level_started", "level_solved"} # Määritellää tunnetut eventtityypit

def validate_event_type(event_type: str | None):
    if event_type is not None and event_type not in ALLOWED_EVENT_TYPES:
        raise HTTPException(status_code=400, detail="Unknown event type")

@router.get("/players/{player_id}/events", response_model=list[EventResponse], status_code=status.HTTP_200_OK)
def get_player_events(
    player_id: int,
    type: str | None = None,
    db: sqlite3.Connection = Depends(get_db)
):
    validate_event_type(type) # Reitti validoi eventtityypin ennen kyselyä
    
    cursor = db.cursor()
    cursor.execute("SELECT id FROM players WHERE id = ?", (player_id,))
    if not cursor.fetchone():
        raise HTTPException(status_code=404, detail="Player not found")
        
    if type:
        cursor.execute(
            "SELECT id, type, detail, timestamp, player_id FROM events WHERE player_id = ? AND type = ?",
            (player_id, type)
        )
    else:
        cursor.execute(
            "SELECT id, type, detail, timestamp, player_id FROM events WHERE player_id = ?",
            (player_id,)
        )
        
    return [dict(row) for row in cursor.fetchall()]

@router.post("/players/{player_id}/events", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_player_event(
    player_id: int,
    event: EventCreate,
    db: sqlite3.Connection = Depends(get_db)
):
    validate_event_type(event.type)
    
    cursor = db.cursor()
    cursor.execute("SELECT id FROM players WHERE id = ?", (player_id,))
    if not cursor.fetchone():
        raise HTTPException(status_code=404, detail="Player not found")
        
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO events (type, detail, timestamp, player_id) VALUES (?, ?, ?, ?)",
        (event.type, event.detail, timestamp, player_id)
    )
    db.commit()
    
    return {
        "id": cursor.lastrowid,
        "type": event.type,
        "detail": event.detail,
        "timestamp": timestamp,
        "player_id": player_id
    }

@router.get("/events", response_model=list[EventResponse], status_code=status.HTTP_200_OK)
def get_all_events(
    type: str | None = None,
    db: sqlite3.Connection = Depends(get_db)
):
    validate_event_type(type)
    
    cursor = db.cursor()
    if type:
        cursor.execute(
            "SELECT id, type, detail, timestamp, player_id FROM events WHERE type = ?",
            (type,)
        )
    else:
        cursor.execute("SELECT id, type, detail, timestamp, player_id FROM events")
        
    return [dict(row) for row in cursor.fetchall()]