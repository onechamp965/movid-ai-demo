from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from portfolio_backend.movid_routine import RoutinePreviewRequest, preview_routine

app = FastAPI()

@app.post("/api/movid")
def routine(body: RoutinePreviewRequest):
    return preview_routine(body)

app.mount("/", StaticFiles(directory=Path(__file__).parent / "apps/movid", html=True))
