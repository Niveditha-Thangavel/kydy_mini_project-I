from fastapi import APIRouter, HTTPException
from app.api.models.notes import Note, Notes
import json
import uuid
import os

router = APIRouter()

NOTES_DIR = "notes_storage"

@router.post("/notes/", response_model=Notes)
async def create_note(notes: Notes):
    notes_id = str(uuid.uuid4())
    file_path = os.path.join(NOTES_DIR, f"{notes_id}.json")
    with open(file_path, "w") as f:
        json.dump(notes.dict(), f)
    return notes

@router.get("/notes/{notes_id}", response_model=Notes)
async def get_notes(notes_id: str):
    file_path = os.path.join(NOTES_DIR, f"{notes_id}.json")
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Notes not found")
    with open(file_path, "r") as f:
        notes = json.load(f)
    return Notes(**notes)
