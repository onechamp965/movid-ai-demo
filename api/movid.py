from fastapi import FastAPI

from portfolio_backend.movid_routine import RoutinePreviewRequest, preview_routine

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)


@app.post("/")
@app.post("/api/movid")
def routine(body: RoutinePreviewRequest):
    return preview_routine(body)
