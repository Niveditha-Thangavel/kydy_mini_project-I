from pydantic import BaseModel
from typing import List, Optional

class Note(BaseModel):
    section: str
    content: str

class Notes(BaseModel):
    notes: List[Note]
    summary: Optional[str] = None
    mindmap: Optional[str] = None
