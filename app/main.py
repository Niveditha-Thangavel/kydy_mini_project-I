from fastapi import FastAPI
from app.api.endpoints import notes, summary, mindmap

app = FastAPI()

app.include_router(notes.router)
app.include_router(summary.router)
app.include_router(mindmap.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}
